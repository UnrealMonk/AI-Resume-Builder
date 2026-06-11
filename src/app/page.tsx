export default function LandingPage() {
  return (
    <div className="flex flex-col items-center justify-center min-h-screen p-8 gap-8">
      <main className="flex flex-col gap-8 items-center text-center max-w-2xl">
        <h1 className="text-4xl font-bold tracking-tight">Resume Shapeshifter</h1>
        <p className="text-lg text-muted-foreground">
          Turn any job description into a truthful, targeted resume rewrite with match scoring, gap analysis, and a side-by-side comparison.
        </p>
        <div className="flex gap-4">
          <a
            href="/tailor"
            className="rounded-full bg-foreground text-background px-8 py-3 text-sm font-medium hover:bg-[#383838] dark:hover:bg-[#ccc] transition-colors"
          >
            Start Tailoring
          </a>
        </div>
      </main>
    </div>
  );
}
