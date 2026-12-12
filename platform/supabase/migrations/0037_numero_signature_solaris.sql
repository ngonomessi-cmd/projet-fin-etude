-- ============================================================================
-- 0037 — Numéro des signatures : « SOL » au lieu du code interne « KHS ».
-- ============================================================================
-- Le numéro d'une signature (ex. 0001/SOL/DG/2026) est imprimé sur le PDF signé
-- et affiché sur la page publique /verifier. Il reprenait le code interne de
-- l'organisation ('KHS'), conservé en base pour ne pas réécrire les règles RLS
-- (cf. 0036). Seule la ligne qui compose le numéro change ; le reste de la
-- fonction est identique à 0028. Les signatures déjà émises gardent leur numéro.
-- Rejouable. À exécuter après la migration 0036.
-- ============================================================================

create or replace function public.reserver_signature(
  p_document_id uuid,
  p_qualite text,
  p_nature text,
  p_langue text,
  p_signataire uuid,
  p_delegation uuid
)
returns jsonb
language plpgsql
security definer
set search_path = public
as $$
declare
  v_moi public.profiles;
  v_doc public.documents;
  v_q public.qualites_signature;
  v_deleg public.delegations_signature;
  v_numero_existant text;
  v_annee integer := extract(year from (now() at time zone 'Africa/Douala'))::integer;
  v_dernier integer;
  v_numero text;
  v_code text;
  v_id uuid;
  v_signataire_nom text;
begin
  select * into v_moi from public.profiles where id = auth.uid();
  select * into v_q from public.qualites_signature where code = p_qualite;
  if v_q.code is null then
    raise exception 'Qualité de signature inconnue.';
  end if;

  select * into v_doc from public.documents where id = p_document_id for update;
  -- Un délégataire ne signe que ce qu'il peut lire en entier : aucun accès
  -- n'est ouvert pour l'occasion.
  if v_doc.id is null or v_doc.organisation <> v_moi.organisation or not public.peut_lire_document(v_doc) then
    raise exception 'Document introuvable.';
  end if;
  if v_doc.statut not in ('valide', 'publie') then
    raise exception 'Seul un document validé ou publié peut être signé.';
  end if;
  if v_doc.format_atelier is null and (v_doc.storage_path is null or lower(v_doc.storage_path) !~ '\.pdf$') then
    raise exception 'Ce document ne peut pas être signé : il doit être rédigé dans la plateforme ou déposé au format PDF.';
  end if;

  -- Une préparation restée en suspens (coupure pendant la production du
  -- PDF) est abandonnée au bout de 10 minutes : son numéro reste au registre.
  update public.signatures set statut = 'abandonnee'
  where document_id = v_doc.id and statut = 'en_preparation' and cree_le < now() - interval '10 minutes';

  select numero into v_numero_existant from public.signatures
  where document_id = v_doc.id and statut in ('en_preparation', 'attente_original', 'valide');
  if v_numero_existant is not null then
    raise exception 'Ce document porte déjà une signature en cours ou valide (n° %).', v_numero_existant;
  end if;

  if p_delegation is not null then
    select * into v_deleg from public.delegations_signature where id = p_delegation;
  end if;
  if p_signataire is not null then
    select nom_complet into v_signataire_nom from public.profiles where id = p_signataire;
  end if;

  insert into public.compteurs_signature (organisation, qualite, annee, dernier)
    values (v_doc.organisation, p_qualite, v_annee, 1)
  on conflict (organisation, qualite, annee) do update set dernier = public.compteurs_signature.dernier + 1
  returning dernier into v_dernier;

  v_numero := lpad(v_dernier::text, 4, '0') || '/'
    || case when v_doc.organisation = 'KHS' then 'SOL' else v_doc.organisation end
    || '/' || p_qualite || '/' || v_annee;
  v_code := public.generer_code_signature();

  insert into public.signatures (
    organisation, document_id, reference_document, titre_document, classification_document,
    nature, qualite, intitule, intitule_en, numero, code, langue,
    signataire_id, signataire_nom, delegation_id, titre_delegataire,
    statut, cree_par, cree_par_nom)
  values (
    v_doc.organisation, v_doc.id, v_doc.reference, v_doc.titre, v_doc.classification,
    p_nature, p_qualite, v_q.intitule, v_q.intitule_en, v_numero, v_code,
    case when p_langue = 'en' then 'en' else 'fr' end,
    p_signataire, v_signataire_nom, v_deleg.id, v_deleg.titre_delegataire,
    'en_preparation', auth.uid(), v_moi.nom_complet)
  returning id into v_id;

  return jsonb_build_object(
    'id', v_id, 'numero', v_numero, 'code', v_code,
    'intitule', v_q.intitule, 'intitule_en', v_q.intitule_en,
    'titre_delegataire', v_deleg.titre_delegataire, 'signataire_nom', v_signataire_nom,
    'document_id', v_doc.id);
end;
$$;
revoke execute on function public.reserver_signature(uuid, text, text, text, uuid, uuid) from public, anon, authenticated;
