"use client";

import { useEffect, useState } from "react";

const API = "http://localhost:8000/matkul";

export default function Beranda() {
  const [matkul, setMatkul] = useState([]);
  const [form, setForm] = useState({
    kode: "",
    nama: "",
    sks: ""
  });
  const [errors, setErrors] = useState({});
  const [pesan, setPesan] = useState("");

  async function ambilData() {
    try {
      const res = await fetch(API);
      if (!res.ok) throw new Error("Gagal mengambil data");
      setMatkul(await res.json());
    } catch (error) {
      setPesan("Gagal mengambil data dari API");
    }
  }

  useEffect(() => {
    ambilData();
  }, []);

  async function tambahMatkul(e) {
    e.preventDefault();
    setErrors({});
    setPesan("");

    try {
      const res = await fetch(API, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          ...form,
          sks: Number(form.sks)
        })
      });

      const data = await res.json();

      if (res.status === 422) {
        const errorBaru = {};
        data.detail.forEach((err) => {
          errorBaru[err.loc[1]] = err.msg;
        });
        setErrors(errorBaru);
      } else if (res.status === 201) {
        setPesan("Mata kuliah berhasil ditambahkan");
        setForm({ kode: "", nama: "", sks: "" });
        ambilData();
      } else {
        setPesan(data.detail || "Gagal menambahkan data");
      }
    } catch (error) {
      setPesan("Gagal terhubung ke API");
    }
  }

  return (
    <main style={{ padding: 24 }}>
      <h1>Daftar Mata Kuliah</h1>

      <table border="1" cellPadding="10"
        style={{ borderCollapse: "collapse" }}>
        <thead>
          <tr>
            <th>Kode</th>
            <th>Nama Mata Kuliah</th>
            <th>SKS</th>
          </tr>
        </thead>
        <tbody>
          {matkul.map((m) => (
            <tr key={m.kode}>
              <td>{m.kode}</td>
              <td>{m.nama}</td>
              <td>{m.sks}</td>
            </tr>
          ))}
        </tbody>
      </table>

      <h2>Tambah Mata Kuliah</h2>

      <form onSubmit={tambahMatkul} noValidate>
        {["kode", "nama", "sks"].map((field) => (
          <div key={field} style={{ marginBottom: 16 }}>
            <label>{field.toUpperCase()}</label>
            <br />
            <input
              type={field === "sks" ? "number" : "text"}
              value={form[field]}
              onChange={(e) =>
                setForm({ ...form, [field]: e.target.value })
              }
              style={{ padding: 8, width: 300 }}
            />
            {errors[field] && (
              <p style={{ color: "red" }}>
                {errors[field]}
              </p>
            )}
          </div>
        ))}
        <button type="submit">Tambah Mata Kuliah</button>
      </form>

      <p>{pesan}</p>
    </main>
  );
}
