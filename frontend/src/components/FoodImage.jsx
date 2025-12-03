export default function FoodImage({ src, alt, className, style }) {
  const handleError = (e) => {
    e.target.src = `https://via.placeholder.com/400x250/6366f1/ffffff?text=${encodeURIComponent(alt)}`
  }

  return (
    <img
      src={src || `https://via.placeholder.com/400x250/6366f1/ffffff?text=${encodeURIComponent(alt)}`}
      alt={alt}
      loading="lazy"
      onError={handleError}
      className={className}
      style={style}
    />
  )
}
