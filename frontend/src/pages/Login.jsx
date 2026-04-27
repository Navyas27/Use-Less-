import { useState } from "react";
import { useNavigate, useLocation } from "react-router-dom";
import toast from "react-hot-toast";
import { useAuth } from "../context/AuthContext";

export default function Login() {
  const { loginUser, registerUser, demoLogin } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();
  const from = location.state?.from?.pathname || "/";
  
  const [isLogin, setIsLogin] = useState(true);
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);

  const handleDemo = async () => {
    setLoading(true);
    try {
      await demoLogin("Priya Sharma", "priya.sharma@example.com");
      toast.success("Welcome back, Priya!");
      navigate(from, { replace: true });
    } catch (err) {
      toast.error("Demo login failed.");
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!email || !password || (!isLogin && !name)) {
      toast.error("Please fill in all fields");
      return;
    }
    
    setLoading(true);
    try {
      if (isLogin) {
        await loginUser(email, password);
        toast.success("Welcome back!");
      } else {
        await registerUser(name, email, password);
        toast.success("Account created successfully! ₹500 welcome bonus added.");
      }
      navigate(from, { replace: true });
    } catch (err) {
      toast.error(err.response?.data?.detail || "Authentication failed. Please check your credentials.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-[80vh] flex items-center justify-center px-4">
      <div className="w-full max-w-md">
        <div className="text-center mb-8">
          <h1 className="text-4xl font-extrabold text-gray-900 mb-1 tracking-tight">
            Use<span className="text-[#578369]">(Less)</span>
          </h1>
          <p className="text-sm text-gray-500 italic font-serif">From shelves to sharing</p>
        </div>

        <div className="card p-8 space-y-6 shadow-md border border-gray-100 bg-[#FFFDFB]">
          
          {/* Tabs */}
          <div className="flex border-b border-gray-200 mb-4">
            <button 
              className={`flex-1 py-2 text-sm font-semibold transition-colors ${isLogin ? 'text-[#578369] border-b-2 border-[#578369]' : 'text-gray-400 hover:text-gray-600'}`}
              onClick={() => setIsLogin(true)}
              type="button"
            >
              Sign In
            </button>
            <button 
              className={`flex-1 py-2 text-sm font-semibold transition-colors ${!isLogin ? 'text-[#578369] border-b-2 border-[#578369]' : 'text-gray-400 hover:text-gray-600'}`}
              onClick={() => setIsLogin(false)}
              type="button"
            >
              Sign Up
            </button>
          </div>

          <form onSubmit={handleSubmit} className="space-y-4">
            {!isLogin && (
              <div>
                <label className="label text-gray-700">Full Name</label>
                <input 
                  className="input border-gray-300 focus:border-[#578369] focus:ring-[#578369]" 
                  value={name} 
                  onChange={(e) => setName(e.target.value)}
                  placeholder="Priya Sharma" 
                  required={!isLogin} 
                />
              </div>
            )}
            <div>
              <label className="label text-gray-700">Email Address</label>
              <input 
                type="email" 
                className="input border-gray-300 focus:border-[#578369] focus:ring-[#578369]" 
                value={email} 
                onChange={(e) => setEmail(e.target.value)}
                placeholder="priya@example.com" 
                required 
              />
            </div>
            <div>
              <label className="label text-gray-700">Password</label>
              <input 
                type="password" 
                className="input border-gray-300 focus:border-[#578369] focus:ring-[#578369]" 
                value={password} 
                onChange={(e) => setPassword(e.target.value)}
                placeholder="••••••••" 
                required 
              />
            </div>
            
            <button type="submit" disabled={loading} className="btn-primary w-full py-3 mt-2 shadow-sm font-bold tracking-wide">
              {loading 
                ? "Processing..." 
                : (isLogin ? "Sign In" : "Create Account")
              }
            </button>
          </form>

          {!isLogin && (
            <p className="text-xs text-center text-gray-400 mt-4">
              By registering, you agree to our Terms of Service. New accounts receive a ₹500 welcome bonus!
            </p>
          )}

          <div className="relative mt-6 mb-4">
            <div className="absolute inset-0 flex items-center"><div className="w-full border-t border-gray-200" /></div>
            <div className="relative flex justify-center text-xs text-gray-400">
              <span className="bg-[#FFFDFB] px-3">or</span>
            </div>
          </div>
          
          <button 
            type="button"
            onClick={handleDemo}
            disabled={loading} 
            className="w-full border border-gray-300 rounded-lg py-3 px-4 text-sm font-medium text-gray-700 hover:bg-gray-50 transition-colors"
          >
            Use Demo Login (Priya Sharma)
          </button>
        </div>
      </div>
    </div>
  );
}
