import React from 'react';

export function ResumeInput({ 
  value, 
  onChange,
  onFileSelect
}: { 
  value: string; 
  onChange: (val: string) => void;
  onFileSelect?: (file: File | null) => void;
}) {
  return (
    <div className="flex flex-col gap-2">
      <label className="font-semibold text-lg">Your Original Resume</label>
      <p className="text-sm text-muted-foreground">Upload a PDF/DOCX or paste your text below.</p>
      
      <div className="flex items-center gap-4 mb-2">
        <input 
          type="file" 
          accept=".pdf,.docx,.txt"
          onChange={(e) => {
            if (e.target.files && e.target.files.length > 0) {
              onFileSelect?.(e.target.files[0]);
              onChange(""); // Clear text if file is uploaded
            }
          }}
          className="file:bg-primary file:text-primary-foreground file:border-0 file:rounded-md file:px-4 file:py-2 file:text-sm file:font-medium hover:file:opacity-90 file:cursor-pointer"
        />
        <span className="text-sm text-muted-foreground">OR</span>
      </div>

      <textarea 
        className="border rounded-md p-4 min-h-[350px] font-mono text-sm resize-y" 
        placeholder="Paste your original resume text here..."
        value={value}
        onChange={(e) => {
          onChange(e.target.value);
          onFileSelect?.(null); // Clear file if text is typed
        }}
      />
    </div>
  );
}
