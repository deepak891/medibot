interface Props {
  role: string;
  collections: string[];
}

"use client";

type Props = {
  username?: string;
  role: string;
};

export default function Sidebar({
  username,
  role,
}: Props) {
  return (
    <aside className="w-72 bg-white border-r p-6">
      <h2 className="text-2xl font-bold mb-6">
        User Information
      </h2>

      <div className="space-y-4">
        <div>
          <p className="text-sm text-gray-500">
            Username
          </p>

          <p className="font-semibold">
            {username}
          </p>
        </div>

        <div>
          <p className="text-sm text-gray-500">
            Active Role
          </p>

          <p className="font-semibold capitalize">
            {role}
          </p>
        </div>
      </div>

      <div className="mt-8 p-4 bg-blue-50 rounded-lg">
        <p className="text-sm text-blue-800">
          Access to medical information is
          controlled by role-based permissions.
        </p>
      </div>
    </aside>
  );
}