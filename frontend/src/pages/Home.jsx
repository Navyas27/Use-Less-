import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { Search, ArrowRight, Leaf, Shield, MessageCircle, Wallet } from "lucide-react";
import api from "../api";
import ProductCard from "../components/ProductCard";

const CATEGORIES = [
  { name: "Electronics", emoji: "📷" },
  { name: "Kitchen", emoji: "🍳" },
  { name: "Tools", emoji: "🔧" },
  { name: "Sports", emoji: "🏊" },
  { name: "Outdoor", emoji: "⛺" },
  { name: "Furniture", emoji: "🪑" },
  { name: "Clothing", emoji: "👗" },
  { name: "Other", emoji: "📦" },
];

const HOW_IT_WORKS = [
  { icon: Search, title: "Find what you need", desc: "Browse hundreds of household items listed by people near you." },
  { icon: MessageCircle, title: "Chat with the owner", desc: "Ask questions, agree on pickup details, and confirm availability." },
  { icon: Wallet, title: "Pay securely via wallet", desc: "Funds are held safely. Deposit is returned when you return the item." },
  { icon: Leaf, title: "Return & review", desc: "Return the item on time, leave a review, and help the community grow." },
];

export default function Home() {
  const [featured, setFeatured] = useState([]);
  const [search, setSearch] = useState("");

  useEffect(() => {
    api.get("/products?limit=6").then((r) => setFeatured(r.data)).catch(() => {});
  }, []);

  return (
    <div className="bg-[#578369] min-h-screen text-white pb-10">
      {/* Hero */}
      <section className="pt-16 pb-8 md:pt-24 md:pb-16">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="max-w-3xl">
            <div className="inline-flex items-center gap-2 bg-white text-[#578369] px-4 py-1.5 rounded-full text-sm font-bold mb-8 shadow-sm">
              <Leaf size={16} /> Sustainable renting for everyone
            </div>
            <h1 className="text-5xl md:text-6xl font-extrabold leading-tight mb-6">
              From shelves<br className="md:hidden" /> to sharing.<br />
              <span className="text-[#EDE8D0] drop-shadow-sm">Save money. Reduce waste.</span>
            </h1>
            <p className="text-white text-xl font-medium mb-10 max-w-2xl leading-relaxed">
              Use(Less) connects you with neighbours who have the household items you need — from cameras to camping tents — available to rent for a day, week, or month.
            </p>
            <div className="flex gap-4 flex-col sm:flex-row">
              <Link to="/browse"
                className="bg-[#EDE8D0] text-gray-900 font-bold px-8 py-4 rounded-xl hover:bg-white transition-all text-center shadow-lg hover:scale-[1.02]">
                Browse Items
              </Link>
              <Link to="/list"
                className="bg-transparent text-white border-2 border-white font-bold px-8 py-4 rounded-xl hover:bg-white hover:text-[#578369] transition-all text-center shadow-lg hover:scale-[1.02]">
                List an Item
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* Quick search */}
      <section className="py-8 border-y border-white/20 relative">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <form onSubmit={(e) => { e.preventDefault(); window.location.href = `/browse?search=${search}`; }}
            className="flex gap-3 max-w-2xl">
            <div className="relative flex-1">
              <Search size={20} className="absolute left-4 top-1/2 -translate-y-1/2 text-gray-400" />
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Search for cameras, drills, tents…"
                className="input pl-12 py-3.5 text-base shadow-inner text-gray-900 border-0"
              />
            </div>
            <button type="submit" className="bg-gray-900 text-white px-8 py-3.5 rounded-xl font-bold hover:bg-black transition shadow-md">Search</button>
          </form>
        </div>
      </section>

      {/* Categories */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-14">
        <h2 className="text-2xl font-bold text-white mb-6 flex items-center gap-2">Browse by Category</h2>
        <div className="grid grid-cols-4 sm:grid-cols-8 gap-4">
          {CATEGORIES.map((c) => (
            <Link key={c.name} to={`/browse?category=${c.name}`}
              className="flex flex-col items-center gap-3 p-4 rounded-2xl bg-white shadow-xl hover:scale-105 hover:shadow-2xl transition-all group">
              <span className="text-3xl drop-shadow-sm">{c.emoji}</span>
              <span className="text-sm font-bold text-gray-700">{c.name}</span>
            </Link>
          ))}
        </div>
      </section>

      {/* Featured listings */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="flex items-center justify-between mb-8">
          <h2 className="text-2xl font-bold text-white">Recently Listed</h2>
          <Link to="/browse" className="text-sm text-white font-bold bg-black/10 px-4 py-2 rounded-full hover:bg-black/20 transition-colors flex items-center gap-1">
            See all <ArrowRight size={16} />
          </Link>
        </div>
        {featured.length === 0 ? (
          <div className="text-center py-20 bg-white/10 rounded-3xl border border-white/20">
            <div className="animate-pulse text-white/80 font-medium text-lg">Loading amazing items…</div>
          </div>
        ) : (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
            {featured.map((p) => <ProductCard key={p.id} product={p} />)}
          </div>
        )}
      </section>

      {/* How it works */}
      <section className="py-20 px-4 border-t border-white/20 mt-12">
        <div className="max-w-7xl mx-auto">
          <h2 className="text-3xl font-extrabold text-white text-center mb-12">How Use(Less) works</h2>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-8">
            {HOW_IT_WORKS.map((step, i) => (
              <div key={i} className="bg-white rounded-3xl p-8 text-center shadow-xl transform transition-transform hover:-translate-y-1">
                <div className="w-14 h-14 bg-[#EDE8D0] rounded-2xl flex items-center justify-center mx-auto mb-5 shadow-sm">
                  <step.icon size={26} className="text-gray-900" />
                </div>
                <div className="text-xs font-black tracking-widest text-[#578369] mb-2">STEP {i + 1}</div>
                <h3 className="text-xl font-bold text-gray-900 mb-3">{step.title}</h3>
                <p className="text-gray-500 font-medium leading-relaxed">{step.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="text-center py-24 px-4 relative overflow-hidden">
        <h2 className="text-4xl font-extrabold mb-4 text-white">Have something to rent out?</h2>
        <p className="text-white mb-10 max-w-lg mx-auto text-xl font-medium leading-relaxed">
          Earn money from items collecting dust at home. Listing is totally free and takes under 5 minutes.
        </p>
        <Link to="/list" className="bg-[#EDE8D0] text-gray-900 font-bold px-10 py-5 rounded-2xl shadow-2xl hover:bg-white hover:scale-105 transition-all inline-block text-lg">
          List your first item →
        </Link>
      </section>
    </div>
  );
}
