import Link from "next/link";
import { traductionServeur } from "@/lib/i18n/serveur";

// Affichée quand la fiche n'existe pas ou que la base refuse sa lecture (règles RLS) :
// le message est volontairement le même dans les deux cas, pour ne pas révéler
// l'existence d'un document qu'on n'a pas le droit de voir.
export default async function DocumentIntrouvable() {
  const { t } = await traductionServeur();
  return (
    <main className="flex min-h-screen items-center justify-center px-4">
      <div className="max-w-md text-center">
        <p className="text-sm font-semibold uppercase tracking-wide text-gold-600">404</p>
        <h1 className="mt-2 font-serif text-2xl font-bold text-navy-950">{t("Document introuvable", "Document not found")}</h1>
        <p className="mt-3 text-sm text-gray-600">
          {t(
            "Ce document n'existe pas, ou vous n'avez pas le droit de le consulter.",
            "This document does not exist, or you are not allowed to view it.",
          )}
        </p>
        <Link href="/documents" className="mt-6 inline-block rounded-md bg-navy-900 px-4 py-2 text-sm font-medium text-white hover:bg-navy-800">
          {t("Retour aux documents", "Back to documents")}
        </Link>
      </div>
    </main>
  );
}
