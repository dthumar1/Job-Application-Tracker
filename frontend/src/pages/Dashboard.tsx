import React, { useEffect, useState } from 'react';
import { DashboardStats } from '../types';
import { jobApplicationApi } from '../services/api';
import StatCard from '../components/StatCard';
import { Briefcase, Calendar, TrendingUp, CheckCircle, XCircle } from 'lucide-react';

const Dashboard: React.FC = () => {
  const [stats, setStats] = useState<DashboardStats | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    loadStats();
  }, []);

  const loadStats = async () => {
    try {
      setLoading(true);
      const data = await jobApplicationApi.getDashboardStats();
      setStats(data);
      setError(null);
    } catch (err) {
      setError('Failed to load dashboard statistics');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="text-gray-500">Loading dashboard...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-red-50 border border-red-200 rounded-md p-4">
        <p className="text-red-800">{error}</p>
      </div>
    );
  }

  if (!stats) return null;

  return (
    <div>
      <h1 className="text-3xl font-bold text-gray-900 mb-6">Dashboard</h1>
      
      <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-3 mb-8">
        <StatCard
          title="Total Applications"
          value={stats.total_applications}
          icon={Briefcase}
          color="blue"
        />
        <StatCard
          title="Applications This Month"
          value={stats.applications_this_month}
          icon={Calendar}
          color="purple"
        />
        <StatCard
          title="Interviews"
          value={stats.interviews}
          icon={TrendingUp}
          color="yellow"
        />
        <StatCard
          title="Offers"
          value={stats.offers}
          icon={CheckCircle}
          color="green"
        />
        <StatCard
          title="Rejections"
          value={stats.rejections}
          icon={XCircle}
          color="red"
        />
      </div>

      <div className="bg-white shadow rounded-lg p-6">
        <h2 className="text-lg font-medium text-gray-900 mb-4">Applications by Status</h2>
        {Object.keys(stats.applications_by_status).length > 0 ? (
          <div className="space-y-3">
            {Object.entries(stats.applications_by_status).map(([status, count]) => (
              <div key={status} className="flex items-center justify-between">
                <span className="text-sm text-gray-600">{status}</span>
                <span className="text-sm font-medium text-gray-900">{count}</span>
              </div>
            ))}
          </div>
        ) : (
          <p className="text-gray-500 text-sm">No applications yet</p>
        )}
      </div>
    </div>
  );
};

export default Dashboard;
