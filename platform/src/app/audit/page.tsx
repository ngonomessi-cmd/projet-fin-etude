import Link from "next/link";
import { creerClientServeur } from "@/lib/supabase/server";
import { NavBar } from "@/components/NavBar";
import type { EntreeAudit } from "@/lib/types";
import { libelleAction } from "@/lib/labels";
import { traductionServeur } from "@/lib/i18n/serveur";
import { chargerNomsAudit, resumerDetails } from "@/lib/audit";

export default async function PageAudit() {
  const supabase = await creerClientServeur();
  const { langue, t, dl } = await traductionServeur();

  // Aucun filtre applicatif : la visibilité (administrateur/auditeur voient
  // tout, les autres ne voient que leurs propres actions ou leurs propres
  // documents) vient uniquement de la policy RLS "lecture_audit_selon_role_ou_propriete".
  const { data } = await supabase
    .from("audit_log")
    .select("*")
    .order("created_at", { ascending: false })
    .limit(200);
  const entrees = (data ?? []) as EntreeAudit[];
  const noms = await chargerNomsAudit(supabase, entrees);
  // Référence des documents cités (seulement ceux que l'agent a le droit de lire).
  const idsDocuments = [...new Set(entrees.map((e) => e.document_id).filter((x): x is string => Boolean(x)))];
  const references: Record<string, string> = {};
  if (idsDocuments.length > 0) {
    const { data: docs } = await supabase.from("documents").select("id, reference").in("id", idsDocuments);
    for (const d of (docs ?? []) as { id: string; reference: string | null }[]) if (d.reference) references[d.id] = d.reference;
  }

  return (
    <div className="flex min-h-screen flex-col lg:flex-row">
      <NavBar />
      <main className="min-w-0 flex-1 overflow-y-auto px-4 py-6 sm:px-8 sm:py-8">
        <div className="mx-auto max-w-4xl">
          <h1 className="mb-1 font-serif text-2xl font-semibold">{t("Journal d'audit", "Audit log")}</h1>
          <p className="mb-6 text-sm text-paper-muted">
            {t(
              "Journal immuable (aucune entrée ne peut être modifiée ni supprimée, même par un administrateur — garanti par un déclencheur PostgreSQL indépendant des policies RLS).",
              "Immutable log (no entry can be edited or deleted, even by an administrator — enforced by a PostgreSQL trigger independent of RLS policies)."
            )}
          </p>

          {entrees.length === 0 ? (
            <p className="rounded-lg border border-paper-200 bg-white p-6 text-sm text-paper-muted">
              {t("Aucune entrée visible pour votre rôle.", "No entries visible for your role.")}
            </p>
          ) : (
            <div className="overflow-x-auto rounded-lg border border-paper-200 bg-white shadow-sm">
              <table className="tableau-empilable w-full min-w-[760px] text-sm">
                <thead className="bg-paper-50 text-left text-paper-muted">
                  <tr>
                    <th className="px-4 py-2.5 font-medium">Date</th>
                    <th className="px-4 py-2.5 font-medium">Action</th>
                    <th className="px-4 py-2.5 font-medium">{t("Par", "By")}</th>
                    <th className="px-4 py-2.5 font-medium">Document</th>
                    <th className="px-4 py-2.5 font-medium">{t("Détails", "Details")}</th>
                  </tr>
                </thead>
                <tbody>
                  {entrees.map((entree) => (
                    <tr key={entree.id} className="border-t border-paper-200">
                      <td className="px-4 py-2.5 whitespace-nowrap text-paper-muted">
                        {new Date(entree.created_at).toLocaleString(dl)}
                      </td>
                      <td data-label="Action" className="px-4 py-2.5 font-medium text-[#1c2029]">{libelleAction(entree.action, langue)}</td>
                      <td data-label={t("Par", "By")} className="px-4 py-2.5 text-paper-muted">{noms[entree.acteur_id] ?? "—"}</td>
                      <td data-label="Document" className="px-4 py-2.5">
                        {entree.document_id ? (
                          <Link href={`/documents/${entree.document_id}`} className="text-gold-600 hover:underline">
                            {references[entree.document_id] ?? t("Voir le document", "View document")}
                          </Link>
                        ) : (
                          <span className="text-paper-soft">—</span>
                        )}
                      </td>
                      <td data-label={t("Détails", "Details")} className="px-4 py-2.5 text-paper-muted">
                        {resumerDetails(entree.action, entree.details, langue, noms) || "—"}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      </main>
    </div>
  );
}
