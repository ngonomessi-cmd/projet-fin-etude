-- ============================================================================
-- 0036 — Démonstration de la soutenance : marque « Solaris » à la place de « KHS Bank ».
-- ============================================================================
-- Le sujet officiel de la soutenance est Solaris (écologie industrielle). Le code
-- interne de l'organisation reste 'KHS' dans toutes les tables (colonne
-- « organisation », règles RLS, compteurs) : le changer imposerait de réécrire
-- toutes les fonctions qui le citent, pour un code que l'utilisateur ne voit pas.
-- Cette migration ne change que ce qui s'affiche :
--   1. les nouvelles références de documents commencent par « SOL » au lieu de « KHS » ;
--   2. le canal général hérité de la migration 0008 prend le titre neutre de 0018 ;
--   3. les catégories de conservation du courrier perdent leur vocabulaire bancaire.
-- Les références déjà attribuées ne changent pas (une référence est immuable).
-- Le nom affiché (« Solaris ») vient de src/lib/organisation.ts ou de NEXT_PUBLIC_ORG_NOM.
-- Rejouable sans effet de bord. À exécuter après la migration 0035.
-- ============================================================================

-- 1. Préfixe des références : 'SOL' pour l'organisation de code 'KHS'
--    (même fonction que 0024, seul le calcul du préfixe change).
create or replace function public.preparer_nouveau_document()
returns trigger
language plpgsql
security definer
set search_path = public
as $$
declare
  v_org text;
  v_prefixe text;
  v_annee integer := extract(year from now())::int;
  v_numero integer;
begin
  v_org := upper(coalesce((select organisation from public.profiles where id = new.owner_id), new.organisation, 'KHS'));
  v_prefixe := case when v_org = 'KHS' then 'SOL' else v_org end;
  insert into public.compteurs_references (organisation, annee, dernier)
    values (v_org, v_annee, 1)
    on conflict (organisation, annee) do update set dernier = public.compteurs_references.dernier + 1
    returning dernier into v_numero;
  new.reference := v_prefixe || '-' || v_annee || '-' || lpad(v_numero::text, 6, '0');

  if coalesce(current_setting('ged.nouvelle_version', true), '') <> 'on' then
    new.version := 1;
    new.version_precedente_id := null;
  end if;
  new.publie_le := null;
  new.archive_le := null;
  new.archive_par := null;
  new.archive_auto := false;
  new.empreinte_sha256 := null;
  new.fin_conservation := null;
  return new;
end;
$$;

-- 2. Canal général créé avant 0018 sous l'ancien titre.
update public.conversations
  set titre = 'Organisation entière'
  where type = 'canal' and canal_general and titre = 'Toute la banque — KHS Bank';

-- 3. Catégories de conservation du courrier (organisation 'KHS').
update public.categories_conservation
  set libelle = 'Contrats, décisions et courrier engageant Solaris'
  where organisation = 'KHS' and code = 'actes';

update public.categories_conservation
  set libelle = 'Dossiers clients et suivi réglementaire des déchets',
      description = 'Courrier lié à un client, à un bordereau de suivi de déchets dangereux ou à la plateforme radioactive : 10 ans après la clôture, puis versement aux archives.'
  where organisation = 'KHS' and code = 'dossiers_clients';

update public.categories_conservation
  set description = replace(description, 'de la banque', 'de Solaris')
  where organisation = 'KHS' and description like '%de la banque%';
