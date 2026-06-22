export default function RetrievalBadge({
  type,
}: {
  type: string;
}) {
  return (
    <span
      className="
        inline-flex
        px-3
        py-1
        rounded-full
        bg-blue-100
        text-blue-700
        text-sm
        font-medium
      "
    >
      {type}
    </span>
  );
}