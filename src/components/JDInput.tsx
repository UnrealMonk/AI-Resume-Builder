import React from 'react';

export function JDInput({ value, onChange }: { value: string; onChange: (val: string) => void }) {
  return (
    <div className="flex flex-col gap-2">
      <label className="font-semibold text-lg">Target Job Description</label>
      <p className="text-sm text-muted-foreground">Paste the requirements and responsibilities here.</p>
      
      <textarea 
        className="border rounded-md p-4 min-h-[410px] font-mono text-sm resize-y" 
        placeholder="Paste the job description here..."
        value={value}
        onChange={(e) => onChange(e.target.value)}
      />
    </div>
  );
}
