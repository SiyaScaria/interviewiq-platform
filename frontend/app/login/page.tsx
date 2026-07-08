"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import axios from "axios";
import { Button } from "../../components/ui/button";

export default function LoginPage() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const router = useRouter();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      const resp = await axios.post("http://localhost:8000/api/v1/auth/login", {
        username: email,
        password,
      });
      localStorage.setItem("access_token", resp.data.access_token);
      router.push("/dashboard");
    } catch (err: any) {
      setError(err?.response?.data?.detail || "Login failed");
    }
  };

  return (
    <section className="flex items-center justify-center min-h-screen bg-slate-950">
      <form onSubmit={handleSubmit} className="bg-slate-900 p-8 rounded-lg shadow-lg w-96 fade-in">
        <h2 className="text-2xl font-bold text-indigo-600 mb-6 text-center">Sign In</h2>
        {error && <p className="text-rose-500 mb-4 text-center">{error}</p>}
        <div className="mb-4">
          <label className="block text-slate-200 mb-1" htmlFor="email">Email</label>
          <input
            id="email"
            type="email"
            required
            className="w-full px-3 py-2 rounded bg-slate-800 text-slate-100 focus:outline-none focus:ring-2 focus:ring-indigo-500"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
          />
        </div>
        <div className="mb-6">
          <label className="block text-slate-200 mb-1" htmlFor="password">Password</label>
          <input
            id="password"
            type="password"
            required
            className="w-full px-3 py-2 rounded bg-slate-800 text-slate-100 focus:outline-none focus:ring-2 focus:ring-indigo-500"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
          />
        </div>
        <Button className="w-full">Log In</Button>
      </form>
    </section>
  );
}
