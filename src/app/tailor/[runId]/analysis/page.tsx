"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { Loader2 } from "lucide-react";

export default function AnalysisPage({ params }: { params: { runId: string } }) {
  const [data, setData] = useState<any>(null);
  const [isTailoring, setIsTailoring] = useState(false);
  const router = useRouter();

  // Use React.use() to unwrap params in Next.js 15+ if needed, but in 14 params is sync.
  // Actually Next 15 expects params to be a Promise. To be safe:
  const [runId, setRunId] = useState<string | null>(null);

  useEffect(() => {
    // Handle Next.js 15 async params safely
    Promise.resolve(params).then((p) => {
      setRunId(p.runId);
      const saved = localStorage.getItem(`run_${p.runId}`);
      if (saved) {
        setData(JSON.parse(saved));
      }
    });
  }, [params]);

  const handleTailor = async () => {
    if (!data || !runId) return;
    setIsTailoring(true);
    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
      const response = await fetch(`${apiUrl}/api/v1/tailor`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          parsed_resume: data.parsed_resume,
          jd_requirements: data.jd_requirements,
          gaps: data.gaps
        }),
      });

      if (!response.ok) {
        throw new Error("Failed to tailor resume");
      }

      const tailorData = await response.json();
      
      const updatedData = { ...data, ...tailorData };
      localStorage.setItem(`run_${runId}`, JSON.stringify(updatedData));
      
      router.push(`/tailor/${runId}/review`);
    } catch (error) {
      console.error(error);
      alert("Error generating tailored resume. Please check backend logs.");
    } finally {
      setIsTailoring(false);
    }
  };

  if (!data) return (
    <div className="container mx-auto p-8 max-w-5xl animate-pulse">
      <div className="h-10 bg-muted rounded w-1/3 mb-6"></div>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
        <div className="md:col-span-1 border rounded-xl p-6 flex flex-col items-center justify-center gap-4">
          <div className="h-6 bg-muted rounded w-1/2"></div>
          <div className="w-32 h-32 bg-muted rounded-full"></div>
          <div className="h-4 bg-muted rounded w-3/4 mt-2"></div>
        </div>
        <div className="md:col-span-2 flex flex-col gap-6">
          {[1, 2, 3].map((i) => (
            <div key={i} className="border rounded-xl p-6 flex flex-col gap-4">
              <div className="h-6 bg-muted rounded w-1/4"></div>
              <div className="space-y-2">
                <div className="h-4 bg-muted rounded w-full"></div>
                <div className="h-4 bg-muted rounded w-5/6"></div>
                <div className="h-4 bg-muted rounded w-4/6"></div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </div>
  );

  const score = data.original_score.overallScore;
  const gaps = data.gaps;

  return (
    <div className="container mx-auto p-8 max-w-5xl">
      <h1 className="text-3xl font-bold mb-6">Analysis Results</h1>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
        <div className="md:col-span-1 border rounded-xl p-6 flex flex-col items-center justify-center gap-4 text-center">
          <h2 className="text-xl font-semibold">Match Score</h2>
          <div className="relative w-32 h-32 flex items-center justify-center rounded-full border-8 border-muted">
            <div className={`text-5xl font-bold ${score >= 80 ? 'text-green-500' : score >= 50 ? 'text-yellow-500' : 'text-red-500'}`}>
              {score}
            </div>
          </div>
          <p className="text-sm text-muted-foreground mt-2">{data.original_score.explanation}</p>
        </div>
        
        <div className="md:col-span-2 flex flex-col gap-6">
          <div className="border rounded-xl p-6 flex flex-col gap-4">
            <h2 className="text-xl font-semibold text-red-500">Missing Skills</h2>
            <div className="flex flex-wrap gap-2">
              {gaps.missingSkills.map((skill: string, i: number) => (
                <span key={i} className="px-3 py-1 bg-red-100 text-red-700 dark:bg-red-950 dark:text-red-300 rounded-full text-sm font-medium">
                  {skill}
                </span>
              ))}
              {gaps.missingSkills.length === 0 && <span className="text-muted-foreground text-sm">None!</span>}
            </div>
          </div>

          <div className="border rounded-xl p-6 flex flex-col gap-4">
            <h2 className="text-xl font-semibold text-yellow-600">Weak Evidence</h2>
            <ul className="list-disc pl-5 space-y-2 text-sm">
              {gaps.weakEvidence.map((ev: string, i: number) => (
                <li key={i}>{ev}</li>
              ))}
              {gaps.weakEvidence.length === 0 && <li className="text-muted-foreground list-none">None!</li>}
            </ul>
          </div>
          
          <div className="border rounded-xl p-6 flex flex-col gap-4">
            <h2 className="text-xl font-semibold text-blue-600">Recommendations</h2>
            <ul className="list-disc pl-5 space-y-2 text-sm">
              {gaps.recommendations.map((rec: string, i: number) => (
                <li key={i}>{rec}</li>
              ))}
            </ul>
          </div>
        </div>
      </div>
      <div className="mt-8 flex justify-end gap-4">
        <button onClick={() => router.push('/tailor')} className="rounded border px-6 py-2 font-medium hover:bg-muted">
          Start Over
        </button>
        <button 
          onClick={handleTailor} 
          disabled={isTailoring}
          className="rounded bg-primary text-primary-foreground px-6 py-2 font-medium hover:opacity-90 disabled:opacity-50 flex items-center justify-center gap-2 min-w-[200px]"
        >
          {isTailoring && <Loader2 className="h-4 w-4 animate-spin" />}
          {isTailoring ? "Generating..." : "Generate Tailored Resume"}
        </button>
      </div>
    </div>
  );
}
