export interface JobApplication {
  id: number;
  company_name: string;
  job_title: string;
  location?: string;
  job_url?: string;
  salary_min?: number;
  salary_max?: number;
  status: string;
  date_applied?: string;
  interview_date?: string;
  notes?: string;
  created_at: string;
  updated_at?: string;
}

export interface JobApplicationCreate {
  company_name: string;
  job_title: string;
  location?: string;
  job_url?: string;
  salary_min?: number;
  salary_max?: number;
  status?: string;
  date_applied?: string;
  interview_date?: string;
  notes?: string;
}

export interface JobApplicationUpdate {
  company_name?: string;
  job_title?: string;
  location?: string;
  job_url?: string;
  salary_min?: number;
  salary_max?: number;
  status?: string;
  date_applied?: string;
  interview_date?: string;
  notes?: string;
}

export interface DashboardStats {
  total_applications: number;
  applications_this_month: number;
  interviews: number;
  offers: number;
  rejections: number;
  applications_by_status: Record<string, number>;
}

export type ApplicationStatus = 
  | 'Interested'
  | 'Applied'
  | 'Recruiter Screen'
  | 'Interview'
  | 'Technical Interview'
  | 'Final Interview'
  | 'Offer'
  | 'Rejected'
  | 'Withdrawn';

export const STATUS_OPTIONS: ApplicationStatus[] = [
  'Interested',
  'Applied',
  'Recruiter Screen',
  'Interview',
  'Technical Interview',
  'Final Interview',
  'Offer',
  'Rejected',
  'Withdrawn'
];
