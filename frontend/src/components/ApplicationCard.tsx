import React from 'react';
import { JobApplication } from '../types';
import { MapPin, DollarSign, Calendar, ExternalLink, Edit2, Trash2 } from 'lucide-react';
import { format } from 'date-fns';

interface ApplicationCardProps {
  application: JobApplication;
  onEdit: (application: JobApplication) => void;
  onDelete: (id: number) => void;
}

const ApplicationCard: React.FC<ApplicationCardProps> = ({ application, onEdit, onDelete }) => {
  const getStatusColor = (status: string) => {
    const colors: Record<string, string> = {
      'Interested': 'bg-gray-100 text-gray-800',
      'Applied': 'bg-blue-100 text-blue-800',
      'Recruiter Screen': 'bg-purple-100 text-purple-800',
      'Interview': 'bg-yellow-100 text-yellow-800',
      'Technical Interview': 'bg-orange-100 text-orange-800',
      'Final Interview': 'bg-pink-100 text-pink-800',
      'Offer': 'bg-green-100 text-green-800',
      'Rejected': 'bg-red-100 text-red-800',
      'Withdrawn': 'bg-gray-100 text-gray-600',
    };
    return colors[status] || 'bg-gray-100 text-gray-800';
  };

  return (
    <div className="bg-white shadow rounded-lg p-6 hover:shadow-md transition-shadow">
      <div className="flex justify-between items-start">
        <div className="flex-1">
          <div className="flex items-center space-x-3 mb-2">
            <h3 className="text-lg font-semibold text-gray-900">{application.job_title}</h3>
            <span className={`px-2 py-1 text-xs font-medium rounded-full ${getStatusColor(application.status)}`}>
              {application.status}
            </span>
          </div>
          
          <p className="text-gray-600 font-medium mb-3">{application.company_name}</p>
          
          <div className="flex flex-wrap gap-4 text-sm text-gray-500">
            {application.location && (
              <div className="flex items-center">
                <MapPin className="h-4 w-4 mr-1" />
                {application.location}
              </div>
            )}
            
            {(application.salary_min || application.salary_max) && (
              <div className="flex items-center">
                <DollarSign className="h-4 w-4 mr-1" />
                {application.salary_min && application.salary_max
                  ? `$${application.salary_min.toLocaleString()} - $${application.salary_max.toLocaleString()}`
                  : application.salary_min
                  ? `$${application.salary_min.toLocaleString()}+`
                  : `Up to $${application.salary_max?.toLocaleString()}`}
              </div>
            )}
            
            {application.date_applied && (
              <div className="flex items-center">
                <Calendar className="h-4 w-4 mr-1" />
                Applied: {format(new Date(application.date_applied), 'MMM d, yyyy')}
              </div>
            )}
            
            {application.interview_date && (
              <div className="flex items-center text-blue-600">
                <Calendar className="h-4 w-4 mr-1" />
                Interview: {format(new Date(application.interview_date), 'MMM d, yyyy')}
              </div>
            )}
          </div>
          
          {application.job_url && (
            <a
              href={application.job_url}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center mt-3 text-sm text-blue-600 hover:text-blue-800"
            >
              <ExternalLink className="h-4 w-4 mr-1" />
              View Job Posting
            </a>
          )}
          
          {application.notes && (
            <div className="mt-3 p-3 bg-gray-50 rounded-md">
              <p className="text-sm text-gray-600">{application.notes}</p>
            </div>
          )}
        </div>
        
        <div className="flex space-x-2 ml-4">
          <button
            onClick={() => onEdit(application)}
            className="p-2 text-gray-400 hover:text-blue-600 hover:bg-blue-50 rounded-md transition-colors"
          >
            <Edit2 className="h-5 w-5" />
          </button>
          <button
            onClick={() => onDelete(application.id)}
            className="p-2 text-gray-400 hover:text-red-600 hover:bg-red-50 rounded-md transition-colors"
          >
            <Trash2 className="h-5 w-5" />
          </button>
        </div>
      </div>
    </div>
  );
};

export default ApplicationCard;
