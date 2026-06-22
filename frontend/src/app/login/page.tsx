"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { DEMO_USERS } from "@/constants/users";

export default function LoginPage() {
  const router = useRouter();

  const [username, setUsername] = useState("");
  const [role, setRole] = useState("doctor");

  const login = () => {
    if (!username.trim()) {
      alert("Please enter a username");
      return;
    }

    localStorage.setItem(
      "medibot_user",
      JSON.stringify({
        username,
        role,
      })
    );

    router.push("/chat");
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-50">
      <div className="bg-white border rounded-lg shadow-md p-8 w-[600px]">
        <h1 className="text-3xl font-bold mb-2">
          MediBot Login
        </h1>

        <p className="text-gray-600 mb-6">
          Sign in using a demo account to test
          role-based access control.
        </p>

        <div className="mb-4">
          <label className="block text-sm font-medium mb-2">
            Username
          </label>

          <input
            type="text"
            placeholder="Enter username"
            value={username}
            onChange={(e) =>
              setUsername(e.target.value)
            }
            className="w-full border rounded-md px-3 py-2"
          />
        </div>

        <div className="mb-6">
          <label className="block text-sm font-medium mb-2">
            Role
          </label>

          <select
            value={role}
            onChange={(e) =>
              setRole(e.target.value)
            }
            className="w-full border rounded-md px-3 py-2"
          >
            <option value="doctor">Doctor</option>
            <option value="nurse">Nurse</option>
            <option value="billing_executive">
              Billing Executive
            </option>
            <option value="technician">
              Technician
            </option>
            <option value="admin">Admin</option>
          </select>
        </div>

        <button
          onClick={login}
          className="w-full bg-blue-600 text-white py-2 rounded-md hover:bg-blue-700"
        >
          Login
        </button>

        <div className="mt-8 border-t pt-4">
          <h2 className="font-semibold mb-2">
            Demo Users
          </h2>

          <div className="text-sm text-gray-600 space-y-1">
            {DEMO_USERS.map((user) => (
              <div key={user.username}>
                <strong>{user.username}</strong> (
                {user.role})
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}