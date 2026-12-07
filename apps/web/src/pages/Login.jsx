import { useState } from "react";
import axios from "axios";
import { motion } from "framer-motion";
import { useNavigate } from "react-router-dom";
import { API_URL } from "../services/config";

export default function Login({ setToken, switchToRegister }) {
  const [data, setData] = useState({ email: "", password: "" });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [showPassword, setShowPassword] = useState(false);

  const navigate = useNavigate();

  const handleLogin = async () => {
    setError("");

    if (!data.email || !data.password) {
      setError("Please fill all fields");
      return;
    }

    if (!data.email.includes("@") || !data.email.includes(".")) {
      setError("Enter a valid email");
      return;
    }

    setLoading(true);

    try {
      const res = await axios.post(`${API_URL}/login`, data);
      const token = res.data?.token;

      if (!token) {
        throw new Error("Token not received");
      }

      localStorage.setItem("token", token);
      setToken(token);
      navigate("/chat");
    } catch (err) {
      let msg = "Login failed";

      if (err.response?.data?.detail) {
        if (Array.isArray(err.response.data.detail)) {
          msg = err.response.data.detail[0].msg;
        } else {
          msg = err.response.data.detail;
        }
      } else if (err.response?.data?.message) {
        msg = err.response.data.message;
      } else if (err.message) {
        msg = err.message;
      }

      setError(msg);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h2 className="text-3xl font-semibold text-white text-center mb-2">
        Welcome Back
      </h2>

      <p className="text-gray-400 text-sm text-center mb-6">
        Login to continue
      </p>

      {error && (
        <div className="mb-4 px-3 py-2 rounded-lg bg-red-500/10 border border-red-500/20">
          <p className="text-red-400 text-xs text-center">{error}</p>
        </div>
      )}

      <div className="relative mb-6">
        <label htmlFor="email" className="sr-only">
          Email
        </label>

        <input
          id="email"
          name="email"
          type="email"
          value={data.email}
          onChange={(e) => setData({ ...data, email: e.target.value })}
          placeholder=" "
          autoComplete="email"
          className="peer w-full px-4 pt-5 pb-2 rounded-xl bg-white/5 border border-white/10 text-white
          focus:outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-500/30 transition"
        />

        <span className="absolute left-4 top-2 text-xs text-gray-400
          peer-placeholder-shown:top-4 peer-placeholder-shown:text-sm
          peer-focus:top-2 peer-focus:text-xs peer-focus:text-blue-400">
          Email
        </span>
      </div>

      <div className="relative mb-6">
        <label htmlFor="password" className="sr-only">
          Password
        </label>

        <input
          id="password"
          name="password"
          type={showPassword ? "text" : "password"}
          value={data.password}
          onChange={(e) => setData({ ...data, password: e.target.value })}
          placeholder=" "
          autoComplete="current-password"
          className="peer w-full px-4 pt-5 pb-2 pr-12 rounded-xl bg-white/5 border border-white/10 text-white
          focus:outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-500/30 transition"
        />

        <span className="absolute left-4 top-2 text-xs text-gray-400
          peer-placeholder-shown:top-4 peer-placeholder-shown:text-sm
          peer-focus:top-2 peer-focus:text-xs peer-focus:text-blue-400">
          Password
        </span>

        <button
          type="button"
          onClick={() => setShowPassword(!showPassword)}
          className="absolute right-3 top-3 text-gray-400 hover:text-white text-sm"
        >
          {showPassword ? "Hide" : "Show"}
        </button>
      </div>

      <motion.button
        whileTap={{ scale: 0.96 }}
        whileHover={{ scale: 1.02 }}
        onClick={handleLogin}
        disabled={loading}
        className="w-full py-3 rounded-xl font-semibold tracking-wide
        bg-gradient-to-r from-blue-500 to-indigo-600
        hover:from-blue-600 hover:to-indigo-700
        shadow-lg shadow-blue-500/20
        transition-all duration-300 disabled:opacity-60"
      >
        {loading ? "Logging in..." : "Login"}
      </motion.button>

      <p className="text-gray-400 text-sm text-center mt-6">
        Don’t have an account?{" "}
        <span
          onClick={switchToRegister}
          className="text-blue-400 cursor-pointer hover:underline"
        >
          Sign up
        </span>
      </p>
    </div>
  );
}
