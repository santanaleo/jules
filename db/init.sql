CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Tabela de Dispositivos
CREATE TABLE IF NOT EXISTS dispositivos (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    device_identifier VARCHAR(255) NOT NULL UNIQUE, -- Ex: hostname
    friendly_name VARCHAR(255),
    tipo VARCHAR(50) NOT NULL DEFAULT 'UNKNOWN',
    hardware_info JSONB DEFAULT '{}'::jsonb,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    last_seen_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Tabela de Métricas (Particionada)
CREATE TABLE IF NOT EXISTS medicoes (
    time TIMESTAMP WITH TIME ZONE NOT NULL,
    dispositivo_id UUID NOT NULL,
    measurement VARCHAR(50) NOT NULL,
    tags JSONB DEFAULT '{}'::jsonb,
    fields JSONB NOT NULL,
    FOREIGN KEY (dispositivo_id) REFERENCES dispositivos(id)
) PARTITION BY RANGE (time);

-- Índices
CREATE INDEX idx_medicoes_disp_time ON medicoes (dispositivo_id, time DESC);
CREATE INDEX idx_medicoes_fields ON medicoes USING GIN (fields);
CREATE INDEX idx_medicoes_time_brin ON medicoes USING BRIN (time);

-- Função de Particionamento Automático
CREATE OR REPLACE FUNCTION criar_particao_proximo_mes()
RETURNS void AS $$
DECLARE
    data_inicio DATE;
    data_fim DATE;
    nome_particao TEXT;
BEGIN
    data_inicio := date_trunc('month', NOW()); -- Cria para o mês atual para garantir
    data_fim := data_inicio + INTERVAL '1 month';
    nome_particao := 'medicoes_' || to_char(data_inicio, 'YYYY_MM');
    EXECUTE format('CREATE TABLE IF NOT EXISTS %I PARTITION OF medicoes FOR VALUES FROM (%L) TO (%L)', nome_particao, data_inicio, data_fim);

    -- Cria também o mês seguinte
    data_inicio := data_inicio + INTERVAL '1 month';
    data_fim := data_inicio + INTERVAL '1 month';
    nome_particao := 'medicoes_' || to_char(data_inicio, 'YYYY_MM');
    EXECUTE format('CREATE TABLE IF NOT EXISTS %I PARTITION OF medicoes FOR VALUES FROM (%L) TO (%L)', nome_particao, data_inicio, data_fim);
END;
$$ LANGUAGE plpgsql;
