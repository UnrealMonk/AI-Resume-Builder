"use client";

import { useState } from "react";
import { ResumeInput } from "@/components/ResumeInput";
import { JDInput } from "@/components/JDInput";
import { useRouter } from "next/navigation";

export default function TailorInputPage() {
  const [resumeText, setResumeText] = useState("");
  const [resumeFile, setResumeFile] = useState<File | null>(null);
  const [jdText, setJdText] = useState("");
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const router = useRouter();

  const handleAnalyze = async () => {
    if (!jdText || (!resumeText && !resumeFile)) {
      alert("Please provide both a resume and a job description.");
      return;
    }
    
    setIsAnalyzing(true);
    try {
      const formData = new FormData();
      formData.append("jd_text", jdText);
      if (resumeFile) {
        formData.append("resume_file", resumeFile);
      } else {
        formData.append("resume_text", resumeText);
      }

      const apiUrl = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
      const response = await fetch(`${apiUrl}/api/v1/analyze`, {
        method: "POST",
        body: formData,
      });

      if (!response.ok) {
        throw new Error("Failed to analyze");
      }

      const data = await response.json();
      
      // For MVP, save result to local storage and route
      const runId = Math.random().toString(36).substring(7);
      localStorage.setItem(`run_${runId}`, JSON.stringify(data));
      
      router.push(`/tailor/${runId}/analysis`);
    } catch (error) {
      console.error(error);
      alert("Error during analysis. Please check the backend logs.");
    } finally {
      setIsAnalyzing(false);
    }
  };

  return (
    <div className="container mx-auto p-8 max-w-6xl">
      <h1 className="text-3xl font-bold mb-8">Create Tailored Resume</h1>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-12">
        <ResumeInput 
          value={resumeText} 
          onChange={setResumeText} 
          onFileSelect={setResumeFile} 
        />
        <JDInput value={jdText} onChange={setJdText} />
      </div>
      <div className="mt-8 flex justify-end">
        <button 
          onClick={handleAnalyze}
          disabled={isAnalyzing}
          className="rounded-md bg-primary text-primary-foreground px-8 py-3 font-medium hover:opacity-90 transition-opacity disabled:opacity-50"
        >
          {isAnalyzing ? "Analyzing Match..." : "Analyze Match"}
        </button>
      </div>
    </div>
  );
}
