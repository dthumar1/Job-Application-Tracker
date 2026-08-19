import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { jobApplicationApi } from '../services/api';
import { JobApplicationCreate } from '../types';
import ApplicationForm from '../components/ApplicationForm';

const ApplicationFormPage: React.FC = () => {
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (data: JobApplicationCreate) => {
    try {
      setLoading(true);
      await jobApplicationApi.createApplication(data);
      navigate('/applications');
    } catch (err) {
      console.error('Failed to create application:', err);
      alert('Failed to create application');
      setLoading(false);
    }
  };

  const handleCancel = () => {
    navigate('/applications');
  };

  return (
    <div>
      <h1 className="text-3xl font-bold text-gray-900 mb-6">Add New Application</h1>
      <ApplicationForm
        onSubmit={handleSubmit}
        onCancel={handleCancel}
        isEdit={false}
      />
    </div>
  );
};

export default ApplicationFormPage;
