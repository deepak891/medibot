interface Props {
    username: string;
    role: string;
}

export default function Header({
                                   username,
                                   role,
                               }: Props) {
    return (
        <header className="h-16 bg-blue-600 text-white px-6 flex items-center justify-between shadow">

            <div>
                <h1 className="text-xl font-bold">
                    🏥 MediBot
                </h1>
            </div>

            <div className="flex items-center gap-3">

                <span>{username}</span>

                <span className="bg-white text-blue-600 px-3 py-1 rounded-full text-sm font-semibold">
          {role.toUpperCase()}

        </span>
                <span className="bg-white text-blue-600 px-3 py-1 rounded-full text-sm font-semibold">
              <button
                  onClick={() => {
                      localStorage.removeItem(
                          "medibot_user"
                      );
                      window.location.href = "/";
                  }}
                  className="px-3 py-1 bg-white text-blue-600 rounded"
              >
                Switch User
            </button>

          </span>

            </div>


        </header>
    );
}