import { z } from 'zod';

export const ContactInfoSchema = z.record(z.string(), z.any());

export const ExperienceEntrySchema = z.object({
  company: z.string(),
  title: z.string(),
  startDate: z.string().optional(),
  endDate: z.string().optional(),
  bullets: z.array(z.string()),
});

export const ProjectEntrySchema = z.object({
  name: z.string(),
  description: z.string(),
  bullets: z.array(z.string()),
});

export const EducationEntrySchema = z.object({
  institution: z.string(),
  degree: z.string(),
  endDate: z.string().optional(),
});

export const CertificationEntrySchema = z.object({
  name: z.string(),
  issuer: z.string(),
  date: z.string().optional(),
});

export const ResumeProfileSchema = z.object({
  contact: ContactInfoSchema,
  summary: z.string(),
  skills: z.array(z.string()),
  experience: z.array(ExperienceEntrySchema),
  projects: z.array(ProjectEntrySchema),
  education: z.array(EducationEntrySchema),
  certifications: z.array(CertificationEntrySchema),
});

export const JobDescriptionProfileSchema = z.object({
  jobTitle: z.string(),
  company: z.string().optional(),
  requiredSkills: z.array(z.string()),
  preferredSkills: z.array(z.string()),
  responsibilities: z.array(z.string()),
  qualifications: z.array(z.string()),
  tools: z.array(z.string()),
  keywords: z.array(z.string()),
  seniorityLevel: z.string(),
  domainSignals: z.array(z.string()),
});

export type ResumeProfile = z.infer<typeof ResumeProfileSchema>;
export type JobDescriptionProfile = z.infer<typeof JobDescriptionProfileSchema>;

export const GapAnalysisSchema = z.object({
  missingSkills: z.array(z.string()),
  weakEvidence: z.array(z.string()),
  recommendations: z.array(z.string()),
});

export const MatchScoreSchema = z.object({
  overallScore: z.number().min(0).max(100),
  explanation: z.string(),
  gapAnalysis: GapAnalysisSchema,
});

export type GapAnalysis = z.infer<typeof GapAnalysisSchema>;
export type MatchScore = z.infer<typeof MatchScoreSchema>;