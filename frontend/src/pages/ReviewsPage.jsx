import { useParams, Link } from "react-router-dom";
import { ChevronLeft } from "lucide-react";
import ReviewsList from "../components/ReviewsList";

export default function ReviewsPage({ type }) {
  const { id } = useParams();

  return (
    <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <Link to="/" onClick={(e) => { e.preventDefault(); window.history.back(); }} className="flex items-center gap-1 text-sm text-gray-500 hover:text-gray-700 mb-6">
        <ChevronLeft size={16} /> Back
      </Link>
      <div className="card p-6">
        <h1 className="text-2xl font-bold text-gray-900 mb-6">
          {type === "product" ? "Product Reviews" : "User Reviews"}
        </h1>
        <ReviewsList type={type} id={id} />
      </div>
    </div>
  );
}
