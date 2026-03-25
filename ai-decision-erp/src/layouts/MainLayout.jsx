import { Link, useLocation, useNavigate } from "react-router-dom";
import { useEffect } from "react";

function MainLayout({ children }) {
  const location = useLocation();
  const navigate = useNavigate();

  useEffect(() => {
    const token = localStorage.getItem('authToken');
    const publicPaths = ['/login', '/register'];
    if (!token && !publicPaths.includes(location.pathname)) {
      navigate('/login');
    }
  }, [location, navigate]);

  return (
    <div className="min-h-screen bg-gray-900 flex">
      
      {/* Sidebar */}
      <div className="w-64 bg-gray-800 p-6">
        <h2 className="text-white text-2xl font-bold mb-8">
          AI ERP
        </h2>

        <nav className="flex flex-col gap-4">
          {localStorage.getItem('authToken') ? (
            <>
              <Link to="/" className="text-gray-300 hover:text-white">
                Dashboard
              </Link>
              <Link to="/ai" className="text-gray-300 hover:text-white">
                AI Insights
              </Link>
              <Link to="/inventory" className="text-gray-300 hover:text-white">
                Inventory
              </Link>
              <Link to="/sales" className="text-gray-300 hover:text-white">
                Sales
              </Link>
              <Link to="/ai-alerts" className="text-gray-300 hover:text-white">
                🤖 AI Alerts
              </Link>
              <button
                onClick={() => { localStorage.removeItem('authToken'); window.location.href = '/login'; }}
                className="text-red-400 hover:text-red-500 text-left"
              >
                Logout
              </button>
            </>
          ) : (
            <>
              <Link to="/login" className="text-gray-300 hover:text-white">
                Login
              </Link>
              <Link to="/register" className="text-gray-300 hover:text-white">
                Register
              </Link>
            </>
          )}
        </nav>
      </div>

      {/* Main Content */}
      <div className="flex-1 p-8">
        {children}
      </div>

    </div>
  );
}

export default MainLayout;