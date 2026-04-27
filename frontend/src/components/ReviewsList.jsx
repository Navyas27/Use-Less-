import { useState, useEffect } from "react";
import { Star } from "lucide-react";
import api from "../api";

export default function ReviewsList({ type, id }) {
  const [reviews, setReviews] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let endpoint = type === "product" ? `/reviews/product/${id}` : `/reviews/user/${id}`;
    api.get(endpoint)
      .then(r => setReviews(r.data))
      .catch()
      .finally(() => setLoading(false));
  }, [type, id]);

  if (loading) return <div className="animate-pulse h-20 bg-gray-100 rounded-lg"></div>;
  if (reviews.length === 0) return <p className="text-gray-500 italic text-sm">No reviews yet.</p>;

  return (
    <div className="space-y-4">
      {reviews.map(review => (
        <div key={review.id} className="p-4 bg-white rounded-xl border border-gray-100 shadow-sm">
          <div className="flex items-center gap-2 mb-2">
            <div className="flex text-yellow-400">
              {[...Array(5)].map((_, i) => (
                <Star key={i} size={16} fill={i < review.rating ? "currentColor" : "none"} />
              ))}
            </div>
            <span className="text-xs text-gray-500">{new Date(review.created_at).toLocaleDateString()}</span>
          </div>
          {review.comment && <p className="text-gray-700 text-sm">{review.comment}</p>}
        </div>
      ))}
    </div>
  );
}
