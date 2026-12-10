-- Registro delle domande (passo 20, docs/piano-passo-20.md, sezione 3.2).
--
-- Da eseguire A MANO da chi mantiene il progetto, dall'editor SQL di
-- Supabase, nel giro 2 (modalità Manual). Il codice non lo esegue mai.
--
-- Solo segnaposti: <utente_app>, <password_app>, <utente_lettura>,
-- <password_lettura>. I valori veri non entrano nel repository: si scrivono
-- nell'editor al momento di eseguire, e l'indirizzo con <utente_app> va solo
-- nel segreto DATABASE_URL_DOMANDE dell'app di prova; quello con
-- <utente_lettura> solo sul PC, per lo script di esportazione.
--
-- Le colonne sono quelle di CAMPI_DOMANDA e CAMPI_SEGNALE in
-- src/registro_domande.py, nello stesso ordine: un campo nuovo va aggiunto
-- in tutti e due i posti.

-- 1. Lo schema, separato da public (che Supabase espone all'interfaccia REST)
CREATE SCHEMA registro;
REVOKE ALL ON SCHEMA registro FROM PUBLIC;

-- 2. Le due tabelle, in sola aggiunta per l'app
CREATE TABLE registro.domande (
    id_risposta          uuid PRIMARY KEY,
    id_sessione          uuid NOT NULL,
    creato_il            timestamptz NOT NULL,
    ente                 text,
    provenienza          text,
    id_risposta_origine  uuid,
    domanda              text,
    risposta             text,
    stop_reason          text,
    decisione_router     jsonb,
    bandi_scelti         jsonb,
    proposti             jsonb,
    candidati            jsonb,
    selezione_ignorata   boolean,
    filtro_bando         jsonb,
    scelti_senza_avviso  jsonb,
    frammenti            jsonb,
    esiti_dati           jsonb,
    richiesta            jsonb,
    bandi_citati         jsonb,
    verifica_livello     text,
    verifica_messaggio   text,
    verifica_esiti       jsonb,
    tempo_totale         double precision,
    tempo_recupero       double precision,
    uso                  jsonb,
    versioni             jsonb,
    errore               text
);

-- Nessuna chiave esterna verso domande: se la riga della domanda non si è
-- scritta, il segnale si scrive lo stesso (piano, sezione 3.2)
CREATE TABLE registro.segnali (
    id_segnale    uuid PRIMARY KEY,
    id_risposta   uuid,
    id_sessione   uuid NOT NULL,
    creato_il     timestamptz NOT NULL,
    tipo          text NOT NULL,
    categoria     text,
    nota          text,
    id_bando      text,
    senza_avviso  boolean,
    ente          text
);

CREATE INDEX ON registro.domande (creato_il);
CREATE INDEX ON registro.segnali (id_risposta);

-- 3. Protezione per righe accesa su tutte e due (decisione del 03/12/2026)
ALTER TABLE registro.domande ENABLE ROW LEVEL SECURITY;
ALTER TABLE registro.segnali ENABLE ROW LEVEL SECURITY;

-- 4. L'utente dell'app: solo INSERT sulle due tabelle, niente altro
CREATE ROLE <utente_app> LOGIN PASSWORD '<password_app>' NOINHERIT;
GRANT USAGE ON SCHEMA registro TO <utente_app>;
GRANT INSERT ON registro.domande, registro.segnali TO <utente_app>;
CREATE POLICY app_aggiunge_domande ON registro.domande
    FOR INSERT TO <utente_app> WITH CHECK (true);
CREATE POLICY app_aggiunge_segnali ON registro.segnali
    FOR INSERT TO <utente_app> WITH CHECK (true);

-- 5. L'utente di sola lettura, per lo script di esportazione dal PC; mai nell'app
CREATE ROLE <utente_lettura> LOGIN PASSWORD '<password_lettura>' NOINHERIT;
GRANT USAGE ON SCHEMA registro TO <utente_lettura>;
GRANT SELECT ON registro.domande, registro.segnali TO <utente_lettura>;
CREATE POLICY lettura_domande ON registro.domande
    FOR SELECT TO <utente_lettura> USING (true);
CREATE POLICY lettura_segnali ON registro.segnali
    FOR SELECT TO <utente_lettura> USING (true);

-- 6. Le viste (piano, sezione 6), con i permessi di chi le interroga
CREATE VIEW registro.vista_domande WITH (security_invoker = true) AS
SELECT
    d.creato_il AT TIME ZONE 'Europe/Rome' AS ora_locale,
    d.id_risposta,
    d.id_sessione,
    d.ente,
    d.provenienza,
    d.domanda,
    left(d.risposta, 300) AS inizio_risposta,
    d.verifica_livello,
    (
        SELECT count(*) FROM jsonb_array_elements(d.verifica_esiti) e
        WHERE e->>'stato' = 'non_trovato'
    ) AS dati_non_trovati,
    (
        SELECT s.tipo FROM registro.segnali s
        WHERE s.id_risposta = d.id_risposta
          AND s.tipo IN ('ha_risposto_si', 'ha_risposto_no')
        ORDER BY s.creato_il DESC LIMIT 1
    ) AS ultimo_giudizio,
    (
        SELECT count(*) FROM registro.segnali s
        WHERE s.id_risposta = d.id_risposta AND s.tipo = 'errore'
    ) AS segnalazioni,
    d.bandi_scelti,
    d.errore
FROM registro.domande d;

CREATE VIEW registro.bandi_senza_avviso_richiesti WITH (security_invoker = true) AS
SELECT
    s.id_bando,
    count(DISTINCT s.id_sessione) AS sessioni,
    min(s.creato_il) AS prima_volta,
    max(s.creato_il) AS ultima_volta
FROM registro.segnali s
WHERE s.tipo IN ('seleziona', 'scelto') AND s.senza_avviso
GROUP BY s.id_bando
ORDER BY sessioni DESC, ultima_volta DESC;

GRANT SELECT ON registro.vista_domande, registro.bandi_senza_avviso_richiesti
    TO <utente_lettura>;

-- 7. Controlli dopo l'esecuzione (sola lettura; misura C5 del piano):
--    la protezione è accesa su tutte e due le tabelle
SELECT relname, relrowsecurity
FROM pg_class
WHERE relnamespace = 'registro'::regnamespace AND relkind = 'r';
--    l'utente dell'app ha solo INSERT
SELECT table_name, privilege_type
FROM information_schema.role_table_grants
WHERE grantee = '<utente_app>'
ORDER BY table_name, privilege_type;

-- 8. Conservazione (decisione D9): ogni mese, a mano
-- DELETE FROM registro.segnali
--     WHERE id_risposta IN (
--         SELECT id_risposta FROM registro.domande
--         WHERE creato_il < now() - interval '12 months');
-- DELETE FROM registro.segnali WHERE creato_il < now() - interval '12 months';
-- DELETE FROM registro.domande WHERE creato_il < now() - interval '12 months';

-- 9. Cancellare una riga (per esempio una domanda con un nome)
-- DELETE FROM registro.segnali WHERE id_risposta = '<id_risposta>';
-- DELETE FROM registro.domande WHERE id_risposta = '<id_risposta>';
