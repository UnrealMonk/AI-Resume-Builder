export default function ExportPage({ params }: { params: { runId: string } }) {
  return (
    <div className="container mx-auto p-8 max-w-4xl text-center">
      <h1 className="text-3xl font-bold mb-6">Export Your Resume</h1>
      <p className="mb-8 text-muted-foreground">
        Your tailored resume is ready. Please review the disclaimers before downloading.
      </p>
      
      <div className="flex flex-col md:flex-row gap-6 justify-center">
        <button className="rounded border px-8 py-4 font-medium text-lg hover:bg-muted transition-colors">
          Download Tailored PDF
        </button>
        <button className="rounded bg-primary text-primary-foreground px-8 py-4 font-medium text-lg hover:opacity-90 transition-opacity">
          Download Comparison PDF
        </button>
      </div>

      <div className="mt-12 text-sm text-muted-foreground max-w-2xl mx-auto border-t pt-8">
        <p><strong>Disclaimer:</strong> Resume Shapeshifter generates tailored content based on your original resume. You are responsible for verifying all content for truthfulness before submitting it to employers.</p>
      </div>
    </div>
  );
}
