"use client";

import { useState } from "react";

interface PDFExportButtonProps {
  parsedResume: any;
  tailoredResume: any;
}

import { Loader2 } from "lucide-react";

export default function PDFExportButton({ parsedResume, tailoredResume }: PDFExportButtonProps) {
  const [isExporting, setIsExporting] = useState(false);

  const handleExport = async () => {
    try {
      setIsExporting(true);
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
      const response = await fetch(`${apiUrl}/api/v1/export-pdf`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ 
          parsed_resume: parsedResume, 
          tailored_resume: tailoredResume 
        }),
      });

      if (!response.ok) throw new Error("Failed to export PDF");

      const blob = await response.blob();
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = 'Tailored_Resume.pdf';
      document.body.appendChild(a);
      a.click();
      a.remove();
      window.URL.revokeObjectURL(url);
    } catch (error) {
      console.error(error);
      alert("Error exporting PDF.");
    } finally {
      setIsExporting(false);
    }
  };

  return (
    <button 
      onClick={handleExport} 
      disabled={isExporting}
      className={`rounded bg-primary text-primary-foreground px-6 py-2 font-medium hover:opacity-90 flex items-center gap-2 ${isExporting ? 'opacity-50 cursor-not-allowed' : ''}`}
    >
      {isExporting && <Loader2 className="h-4 w-4 animate-spin" />}
      {isExporting ? 'Generating PDF...' : 'Export to PDF'}
    </button>
  );
}
