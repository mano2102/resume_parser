"use client";

import { useEffect, useState } from "react";
import api from "../lib/api";
import { clearTokens, getAccessToken, getRefreshToken, setAccessToken, setRefreshToken } from "../lib/auth";
import type { LoginRequest, LoginResponse, RegisterRequest } from "../types/auth";

export default function Home() {
    const [username, setUsername] = useState("");
    const [password, setPassword] = useState("");
    const [email, setEmail] = useState("");
    const [isLoggedIn, setIsLoggedIn] = useState(false);
    const [message, setMessage] = useState("");
    const [tokenInfo, setTokenInfo] = useState<LoginResponse | null>(null);

    useEffect(() => {
        setIsLoggedIn(Boolean(getAccessToken()));
    }, []);

    const handleLogin = async () => {
        setMessage("");
        try {
            const request: LoginRequest = { username, password };
            const response = await api.post<LoginResponse>("/api/auth/login", request);
            setAccessToken(response.data.accessToken);
            setRefreshToken(response.data.refreshToken);
            setTokenInfo(response.data);
            setIsLoggedIn(true);
            setMessage("Logged in successfully.");
        } catch (error) {
            setMessage("Login failed. Check credentials and try again.");
        }
    };

    const handleLogout = () => {
        clearTokens();
        setIsLoggedIn(false);
        setTokenInfo(null);
        setMessage("Logged out.");
    };

    const handleRegister = async () => {
        setMessage("");
        try {
            const request: RegisterRequest = { username, email, password };
            await api.post("/api/auth/register", request);
            setMessage("Registration complete. Please log in.");
        } catch (error) {
            setMessage("Registration failed. Verify input and try again.");
        }
    };

    return (
        <main className="min-h-screen bg-slate-950 text-slate-100 py-10 px-4 sm:px-6 lg:px-8">
            <div className="mx-auto max-w-4xl rounded-3xl border border-slate-800 bg-slate-900/90 p-8 shadow-2xl shadow-slate-950/20">
                <div className="mb-8 space-y-3">
                    <p className="text-sm uppercase tracking-[0.3em] text-cyan-300">HireSense AI</p>
                    <h1 className="text-4xl font-semibold tracking-tight text-white">Enterprise Authentication Portal</h1>
                    <p className="max-w-3xl text-slate-400">
                        Authenticate with the centralized auth service, then use the dashboard to interact with backend services through the API gateway.
                    </p>
                </div>

                {!isLoggedIn ? (
                    <div className="space-y-6">
                        <div className="grid gap-4 sm:grid-cols-2">
                            <label className="block rounded-3xl border border-slate-800 bg-slate-950 p-4">
                                <span className="mb-2 block text-sm font-semibold text-slate-300">Username</span>
                                <input
                                    value={username}
                                    onChange={(e) => setUsername(e.target.value)}
                                    className="w-full rounded-2xl border border-slate-700 bg-slate-900 p-3 text-sm text-slate-100 outline-none focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/20"
                                    placeholder="your.username"
                                />
                            </label>
                            <label className="block rounded-3xl border border-slate-800 bg-slate-950 p-4">
                                <span className="mb-2 block text-sm font-semibold text-slate-300">Email</span>
                                <input
                                    type="email"
                                    value={email}
                                    onChange={(e) => setEmail(e.target.value)}
                                    className="w-full rounded-2xl border border-slate-700 bg-slate-900 p-3 text-sm text-slate-100 outline-none focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/20"
                                    placeholder="you@example.com"
                                />
                            </label>
                        </div>

                        <label className="block rounded-3xl border border-slate-800 bg-slate-950 p-4">
                            <span className="mb-2 block text-sm font-semibold text-slate-300">Password</span>
                            <input
                                type="password"
                                value={password}
                                onChange={(e) => setPassword(e.target.value)}
                                className="w-full rounded-2xl border border-slate-700 bg-slate-900 p-3 text-sm text-slate-100 outline-none focus:border-cyan-400 focus:ring-2 focus:ring-cyan-400/20"
                                placeholder="********"
                            />
                        </label>

                        <div className="flex flex-col gap-3 sm:flex-row sm:items-center">
                            <button
                                type="button"
                                onClick={handleLogin}
                                className="inline-flex items-center justify-center rounded-3xl bg-cyan-500 px-5 py-3 text-sm font-semibold text-slate-950 transition hover:bg-cyan-400"
                            >
                                Sign in
                            </button>
                            <button
                                type="button"
                                onClick={handleRegister}
                                className="inline-flex items-center justify-center rounded-3xl border border-slate-700 bg-slate-900 px-5 py-3 text-sm font-semibold text-slate-100 transition hover:border-cyan-400 hover:text-white"
                            >
                                Register
                            </button>
                        </div>
                    </div>
                ) : (
                    <div className="space-y-6">
                        <div className="rounded-3xl border border-slate-800 bg-slate-950 p-6">
                            <h2 className="text-2xl font-semibold text-white">Signed in</h2>
                            <p className="mt-2 text-sm text-slate-400">Your token is available for authenticated API requests through the gateway.</p>
                            <div className="mt-4 text-sm text-slate-300">
                                <div>Access token active: {tokenInfo?.accessToken ? "yes" : "no"}</div>
                                <div>Refresh token active: {tokenInfo?.refreshToken ? "yes" : "no"}</div>
                            </div>
                        </div>

                        <div className="flex flex-col gap-3 sm:flex-row sm:items-center">
                            <button
                                type="button"
                                onClick={handleLogout}
                                className="inline-flex items-center justify-center rounded-3xl bg-rose-500 px-5 py-3 text-sm font-semibold text-white transition hover:bg-rose-400"
                            >
                                Sign out
                            </button>
                        </div>
                    </div>
                )}

                {message ? (
                    <div className="mt-6 rounded-3xl border border-slate-800 bg-slate-900 p-4 text-sm text-slate-200">
                        {message}
                    </div>
                ) : null}
            </div>
        </main>
    );
}
