// Mise en forme lisible des entrées du journal d'audit : la base enregistre les détails
// en JSON (identifiants, codes internes) ; on les traduit ici en une phrase courte.
import type { Langue } from "@/lib/i18n/plateforme";
import { LABEL_CLASSIFICATION, LABEL_NATURE, LABEL_ROLE, LABEL_STATUT } from "@/lib/labels";

type Details = Record<string, unknown> | null | undefined;
type Noms = Record<string, string>;

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

const EN: Record<string, string> = {
  brouillon: "draft", en_verification: "under review", valide: "validated", rejete: "rejected", publie: "published",
  lecture: "read-only", ecriture: "can edit", texte: "text", tableur: "spreadsheet", presentation: "presentation",
};

const QUALITES: Record<string, [string, string]> = { DG: ["Directeur général", "Director General"] };
const FORMATS: Record<string, [string, string]> = {
  texte: ["texte", "text"], tableur: ["tableur", "spreadsheet"], presentation: ["présentation", "presentation"],
};
const FICHIERS: Record<string, [string, string]> = {
  pdf: ["PDF signé", "signed PDF"], original: ["original signé", "signed original"], bon: ["bon à signer", "to-sign copy"],
};

/** Identifiants de profils cités dans les détails (pour aller chercher leurs noms). */
export function profilsCites(details: Details): string[] {
  if (!details) return [];
  const ids: string[] = [];
  for (const v of Object.values(details)) {
    if (typeof v === "string" && UUID.test(v)) ids.push(v);
    if (Array.isArray(v)) for (const x of v) if (typeof x === "string" && UUID.test(x)) ids.push(x);
  }
  return ids;
}

function personnes(ids: unknown, noms: Noms, en: boolean): string {
  const liste = (Array.isArray(ids) ? ids : [ids]).filter((x): x is string => typeof x === "string");
  const connus = liste.map((id) => noms[id]).filter(Boolean);
  if (liste.length === 0) return "";
  if (connus.length === liste.length && liste.length <= 3) return connus.join(", ");
  return en ? `${liste.length} people` : `${liste.length} personne${liste.length > 1 ? "s" : ""}`;
}

function statut(s: unknown, en: boolean): string {
  if (typeof s !== "string") return "";
  if (en) return EN[s] ?? s;
  return (LABEL_STATUT as Record<string, string>)[s]?.toLowerCase() ?? s;
}

/** Phrase courte résumant les détails d'une entrée ; chaîne vide s'il n'y a rien d'utile à dire. */
export function resumerDetails(action: string, details: Details, langue: Langue, noms: Noms = {}): string {
  const en = langue === "en";
  const d = details ?? {};
  const s = (k: string) => (typeof d[k] === "string" && (d[k] as string).trim() !== "" ? (d[k] as string).trim() : null);
  const morceaux: string[] = [];
  const ajouter = (x: string | null | false | undefined) => { if (x) morceaux.push(x); };

  switch (action) {
    case "transition_statut":
      ajouter(en ? `now ${statut(d.nouveau_statut, en)}` : `désormais ${statut(d.nouveau_statut, en)}`);
      ajouter(s("commentaire") && `« ${s("commentaire")} »`);
      break;
    case "partage": {
      const qui = personnes(d.profils, noms, en);
      const droit = d.droit === "ecriture" ? (en ? "can edit" : "en modification") : (en ? "read-only" : "en lecture");
      ajouter(qui && (en ? `${droit}, with ${qui}` : `${droit}, avec ${qui}`));
      ajouter(d.conversation ? (en ? "and a conversation" : "et une conversation") : null);
      break;
    }
    case "retrait_partage":
      ajouter(personnes(d.profil ?? d.profils, noms, en));
      break;
    case "creation_atelier": {
      const f = s("format");
      ajouter(f && (FORMATS[f]?.[en ? 1 : 0] ?? f));
      ajouter(d.modele ? (en ? "from a template" : "à partir d'un modèle") : (en ? "blank page" : "page vierge"));
      break;
    }
    case "classement": {
      const nat = (x: unknown) => (typeof x === "string" ? (LABEL_NATURE as Record<string, string>)[x] ?? x : "");
      ajouter(d.nouvelle ? `${nat(d.ancienne) || "—"} → ${nat(d.nouvelle)}` : null);
      break;
    }
    case "changement_role": {
      const role = (x: unknown) => (typeof x === "string" ? (LABEL_ROLE as Record<string, string>)[x] ?? x : "");
      ajouter(personnes(d.utilisateur_cible ?? d.profil ?? d.utilisateur, noms, en));
      ajouter(d.nouveau_role ? `${role(d.ancien_role) || "—"} → ${role(d.nouveau_role)}` : null);
      break;
    }
    default: {
      ajouter(s("numero") && `n° ${s("numero")}`);
      const q = s("qualite");
      ajouter(q && (QUALITES[q]?.[en ? 1 : 0] ?? q));
      ajouter(d.par_delegation === true && (en ? "by delegation" : "par délégation"));
      const f = s("fichier");
      ajouter(f && (FICHIERS[f]?.[en ? 1 : 0] ?? f));
      ajouter(s("classification") && ((LABEL_CLASSIFICATION as Record<string, string>)[s("classification")!] ?? s("classification")));
      ajouter(typeof d.version === "number" && `v${d.version}`);
      ajouter(s("depuis") && (en ? `from ${s("depuis")}` : `à partir de ${s("depuis")}`));
      ajouter(s("fin_conservation") && (en ? `kept until ${s("fin_conservation")!.slice(0, 10)}` : `conservé jusqu'au ${s("fin_conservation")!.slice(0, 10).split("-").reverse().join("/")}`));
      ajouter(s("nom"));
      ajouter(s("motif") && (en ? `reason: ${s("motif")}` : `motif : ${s("motif")}`));
      ajouter(d.remplacement === true && (en ? "replacement" : "remplacement"));
      const emp = s("empreinte") ?? s("empreinte_sha256");
      ajouter(emp && `${en ? "fingerprint" : "empreinte"} ${emp.slice(0, 12)}…`);
      ajouter(typeof d.conforme === "boolean" && (d.conforme ? (en ? "intact" : "intègre") : (en ? "ALTERED" : "ALTÉRÉ")));
    }
  }
  return morceaux.join(", ");
}

/** Noms des auteurs et des personnes citées dans une liste d'entrées (lecture soumise aux règles RLS). */
export async function chargerNomsAudit(
  supabase: { from: (table: string) => any },
  entrees: { acteur_id: string | null; details: Details }[],
): Promise<Noms> {
  const ids = new Set<string>();
  for (const e of entrees) {
    if (e.acteur_id) ids.add(e.acteur_id);
    for (const id of profilsCites(e.details)) ids.add(id);
  }
  if (ids.size === 0) return {};
  const { data } = await supabase.from("profiles").select("id, nom_complet").in("id", [...ids]);
  const noms: Noms = {};
  for (const p of (data ?? []) as { id: string; nom_complet: string | null }[]) if (p.nom_complet) noms[p.id] = p.nom_complet;
  return noms;
}
