import { Routes, Route, NavLink } from "react-router-dom";
import SearchPage from "./pages/SearchPage";
import UploadPage from "./pages/UploadPage";

export default function App() {
  return (
    <div className="min-h-screen flex flex-col">
      <header className="border-b border-gray-800 px-6 py-4 flex items-center gap-8">
        <span className="text-xl font-bold tracking-tight text-white">
          Vector<span className="text-indigo-400">Scope</span>
        </span>
        <nav className="flex gap-6 text-sm font-medium">
          <NavLink
            to="/"
            end
            className={({ isActive }) =>
              isActive ? "text-indigo-400" : "text-gray-400 hover:text-white transition-colors"
            }
          >
            Search
          </NavLink>
          <NavLink
            to="/upload"
            className={({ isActive }) =>
              isActive ? "text-indigo-400" : "text-gray-400 hover:text-white transition-colors"
            }
          >
            Upload
          </NavLink>
        </nav>
      </header>

      <main className="flex-1 px-6 py-10 max-w-4xl mx-auto w-full">
        <Routes>
          <Route path="/" element={<SearchPage />} />
          <Route path="/upload" element={<UploadPage />} />
        </Routes>
      </main>

      <footer className="border-t border-gray-800 px-6 py-4 text-center text-xs text-gray-600">
        VectorScope — production-grade ML-powered retrieval, running locally.
      </footer>
    </div>
  );
}
