// Adaptor uji: API mirip Cloudflare D1 di atas SQLite asli (node:sqlite, in-memory).
// Hanya bentuk yang dipakai kode produksi: prepare(sql).bind(...).all()/first()/run(), dan batch([stmt]).
// Parameter bernomor ?1..?n (seperti D1) diikat per nomor, jadi ?n boleh dipakai berulang.
// Sengaja ketat seperti D1: undefined tidak bisa diikat (D1_TYPE_ERROR), jadi kode produksi harus memakai null.
// Jumlah nilai bind juga harus pas dengan jumlah parameter SQL ("Wrong number of parameter bindings"), baik kurang
// maupun lebih; tanpa ini node:sqlite diam-diam mengisi NULL untuk ?N yang tidak diikat.
import { DatabaseSync } from 'node:sqlite';

const plain = (row) => (row ? { ...row } : row); // baris node:sqlite ber-prototype null; D1 memberi objek biasa

// Jumlah parameter menurut aturan sqlite3_bind_parameter_count: ?N memakai nomor N, ? polos memakai (tertinggi + 1).
// Literal string, identifier berkutip, dan komentar dibuang dulu supaya "?" di dalamnya tidak ikut terhitung.
const paramCount = (sql) => {
  const s = sql.replace(/'(?:[^']|'')*'|"(?:[^"]|"")*"|--[^\n]*|\/\*[\s\S]*?\*\//g, ' ');
  let max = 0;
  for (const m of s.matchAll(/\?(\d*)/g)) max = m[1] ? Math.max(max, Number(m[1])) : max + 1;
  return max;
};

export function makeD1() {
  const sqlite = new DatabaseSync(':memory:');

  const bindArgs = (sql, args) => {
    if (!args.length) return [];
    if (/\?\d/.test(sql)) return [Object.fromEntries(args.map((v, i) => [`?${i + 1}`, v]))];
    return args;
  };

  const exec = (sql, args) => {
    if (args.length !== paramCount(sql)) throw new Error('D1_ERROR: Wrong number of parameter bindings for SQL query.');
    const stmt = sqlite.prepare(sql);
    const params = bindArgs(sql, args);
    if (stmt.columns().length) {
      const rows = stmt.all(...params).map(plain);
      return { success: true, results: rows, meta: { changes: 0, last_row_id: 0, rows_read: rows.length } };
    }
    const r = stmt.run(...params);
    return { success: true, results: [], meta: { changes: Number(r.changes), last_row_id: Number(r.lastInsertRowid) } };
  };

  const statement = (sql, args = []) => ({
    sql,
    args,
    bind: (...next) => statement(sql, next),
    async all() { return exec(sql, args); },
    async run() { return exec(sql, args); },
    async first(col) {
      const row = exec(sql, args).results[0];
      if (!row) return null;
      return col === undefined ? row : (row[col] ?? null);
    },
  });

  return {
    sqlite, // akses langsung untuk pemeriksaan di tes saja
    prepare: (sql) => statement(sql),
    async batch(stmts) {
      sqlite.exec('BEGIN');
      try {
        const out = stmts.map((s) => exec(s.sql, s.args));
        sqlite.exec('COMMIT');
        return out;
      } catch (e) {
        sqlite.exec('ROLLBACK');
        throw e;
      }
    },
  };
}
