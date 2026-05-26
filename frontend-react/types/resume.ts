export interface ResumePayload {
  rawText: string;
  cleanText: string;
  source: string;
}

export interface ResumeResponse extends ResumePayload {
  id: number;
}
