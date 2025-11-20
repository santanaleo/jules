const fastify = require('fastify')({ logger: true });
const { Client } = require('pg');

const client = new Client({
  connectionString: process.env.DATABASE_URL,
});

fastify.post('/telemetry', async (request, reply) => {
  const { device_identifier, friendly_name, tipo, hardware_info, measurements } = request.body;

  try {
    // Upsert a new device
    const deviceResult = await client.query(
      `INSERT INTO dispositivos (device_identifier, friendly_name, tipo, hardware_info, last_seen_at)
       VALUES ($1, $2, $3, $4, NOW())
       ON CONFLICT (device_identifier) DO UPDATE
       SET friendly_name = EXCLUDED.friendly_name,
           tipo = EXCLUDED.tipo,
           hardware_info = EXCLUDED.hardware_info,
           last_seen_at = NOW()
       RETURNING id`,
      [device_identifier, friendly_name, tipo, hardware_info]
    );
    const dispositivo_id = deviceResult.rows[0].id;

    // Insert measurements
    for (const measurement of measurements) {
      const { time, measurement: measurement_name, tags, fields } = measurement;
      await client.query(
        'INSERT INTO medicoes (time, dispositivo_id, measurement, tags, fields) VALUES ($1, $2, $3, $4, $5)',
        [time, dispositivo_id, measurement_name, tags, fields]
      );
    }

    reply.code(201).send({ message: 'Telemetry data received' });
  } catch (err) {
    fastify.log.error(err);
    reply.code(500).send({ message: 'Internal Server Error' });
  }
});

const start = async () => {
  try {
    await client.connect();
    fastify.log.info('Database connected');

    // Create the required table partition
    await client.query(`SELECT criar_particao_proximo_mes();`);
    fastify.log.info('Table partition function executed');

    await fastify.listen({ port: 3000, host: '0.0.0.0' });
  } catch (err) {
    fastify.log.error(err);
    process.exit(1);
  }
};

start();
