// Point unique de personnalisation de la marque affichée dans l'interface.
// Même code, deux instances possibles (ex. Solaris pour la soutenance,
// une autre organisation en parallèle) : seules ces variables d'environnement
// changent d'un déploiement Vercel à l'autre — aucune valeur ci-dessous
// n'est en dur ailleurs dans le code. Sans ces variables (déploiement
// existant inchangé), les valeurs par défaut affichent la marque Solaris
// de la démonstration (sujet officiel de la soutenance).
export const NOM_ORGANISATION = process.env.NEXT_PUBLIC_ORG_NOM?.trim() || "Solaris";

// Nom affiché sur la version anglaise du site public ; à défaut, le nom
// ci-dessus est repris tel quel.
export const NOM_ORGANISATION_EN = process.env.NEXT_PUBLIC_ORG_NOM_EN?.trim() || NOM_ORGANISATION;

export function nomOrganisation(locale: "fr" | "en"): string {
  return locale === "en" ? NOM_ORGANISATION_EN : NOM_ORGANISATION;
}

// Code interne de l'organisation en base (colonne « organisation ») : il reste
// "KHS" pour la démonstration, dont les données ont été créées sous ce code ;
// il n'est jamais affiché (les références de documents portent « SOL », cf.
// migration 0036).
export const SIGLE_ORGANISATION = process.env.NEXT_PUBLIC_ORG_SIGLE?.trim() || "KHS";

// Lettre affichée dans le logo carré de la barre latérale / page de connexion
// — utilisée seulement si aucune image de logo n'est fournie ci-dessous.
export const INITIALE_LOGO = (process.env.NEXT_PUBLIC_ORG_LOGO_LETTRE?.trim() || NOM_ORGANISATION.charAt(0) || "S").toUpperCase();

// Chemin (sous public/) ou URL complète d'un vrai logo image, déposé dans le
// dépôt (ex. "/logos/mon-logo.png") — prioritaire sur le badge-lettre
// ci-dessus quand il est défini. Laissé vide, chaque déploiement garde son
// badge-lettre (aucun fichier image n'est donc affiché pour les autres
// organisations qui partagent ce même code).
export const URL_LOGO_ORGANISATION = process.env.NEXT_PUBLIC_ORG_LOGO_URL?.trim() || null;

// Deux couleurs d'ancrage (format hexadécimal), à partir desquelles toute la
// gamme "navy" (fonds sombres) et "gold" (accents) est générée (cf.
// src/lib/couleurs.ts) — jamais une dizaine de nuances à choisir à la main.
// Laissées vides, les couleurs KHS Bank actuelles restent inchangées (aucun
// calcul n'est fait, au lieu de risquer de les reproduire à l'identique par
// calcul).
export const COULEUR_PRIMAIRE = process.env.NEXT_PUBLIC_ORG_COULEUR_PRIMAIRE?.trim() || null;
export const COULEUR_ACCENT = process.env.NEXT_PUBLIC_ORG_COULEUR_ACCENT?.trim() || null;

// Liseré tricolore optionnel sous le logo (ex. couleurs du drapeau national),
// une liste de 2 à 4 couleurs séparées par des virgules. Vide par défaut.
export const RUBAN_COULEURS = (process.env.NEXT_PUBLIC_ORG_COULEUR_RUBAN?.trim() || "")
  .split(",")
  .map((c) => c.trim())
  .filter(Boolean);

// Mention en bas du panneau de la page de connexion — par défaut celle de la
// démonstration académique KHS Bank ; à remplacer pour un déploiement réel.
export const MENTION_CONNEXION =
  process.env.NEXT_PUBLIC_ORG_MENTION_CONNEXION?.trim() || "Démonstration du Lot F — Audit de sécurité et GED sécurisée.";

// Version anglaise (plateforme bilingue) ; à défaut, la mention personnalisée
// est reprise telle quelle.
export const MENTION_CONNEXION_EN =
  process.env.NEXT_PUBLIC_ORG_MENTION_CONNEXION_EN?.trim() ||
  process.env.NEXT_PUBLIC_ORG_MENTION_CONNEXION?.trim() ||
  "Lot F demonstration — Security audit and secure EDMS.";

// Active le site public institutionnel (page d'accueil, pages statiques,
// actualités) à la place de la redirection directe vers /documents. Désactivé
// par défaut : la démonstration académique KHS Bank garde son comportement
// actuel (/ → /documents) sans aucun changement.
export const SITE_PUBLIC_ACTIF = process.env.NEXT_PUBLIC_ORG_SITE_PUBLIC === "true";

// Coordonnées affichées dans le pied de page du site public. Chaque champ est
// facultatif : une ligne vide n'est pas affichée. Par défaut, seul le siège
// (Yaoundé) et les horaires usuels de l'administration apparaissent — à
// remplacer par les coordonnées réelles via les variables d'environnement.
export const CONTACT_ORGANISATION = {
  adresse: process.env.NEXT_PUBLIC_ORG_ADRESSE?.trim() ?? "Yaoundé, Cameroun",
  telephone: process.env.NEXT_PUBLIC_ORG_TELEPHONE?.trim() ?? "",
  email: process.env.NEXT_PUBLIC_ORG_EMAIL?.trim() ?? "",
  jours: process.env.NEXT_PUBLIC_ORG_JOURS?.trim() || "Lundi au vendredi",
  joursEn: process.env.NEXT_PUBLIC_ORG_JOURS_EN?.trim() || "Monday to Friday",
  heures: process.env.NEXT_PUBLIC_ORG_HEURES?.trim() || "7h30 – 15h30",
};

// Active le service du courrier (arrivée, départ, conservation) : menu, pages
// et pastille. Désactivé par défaut — le déploiement KHS Bank reste inchangé.
export const COURRIER_ACTIF = process.env.NEXT_PUBLIC_ORG_COURRIER === "true";
