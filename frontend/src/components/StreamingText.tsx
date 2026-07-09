export default function StreamingText({ text }: { text: string }) {
  return (
    <span className="whitespace-pre-wrap">
      {text}
      <span className="inline-block h-4 w-0.5 animate-pulse align-middle bg-current opacity-60" />
    </span>
  );
}
