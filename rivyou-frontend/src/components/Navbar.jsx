import { useNavigate } from "react-router-dom";

export default function Navbar() {
  const navigate = useNavigate();

  const logout = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("user");
    navigate("/");
  };

  const user = JSON.parse(localStorage.getItem("user"));

  return (
    <nav className="bg-white shadow px-8 py-4 flex justify-between items-center rounded-xl mb-8">

      <div>
        <h1 className="text-2xl font-bold">
          🔍 Rivyou Search
        </h1>
      </div>

      <div className="flex items-center gap-4">

        <span className="text-gray-600">
          {user?.username}
        </span>

        <button
          onClick={logout}
          className="bg-red-500 text-white px-4 py-2 rounded-lg"
        >
          Logout
        </button>

      </div>

    </nav>
  );
}