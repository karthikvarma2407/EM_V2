import React from 'react';
import { Link } from 'react-router-dom';
import { 
  UserGroupIcon, 
  ClipboardDocumentCheckIcon, 
  ChartBarIcon,
  DocumentArrowUpIcon,
  ClockIcon,
  CheckCircleIcon
} from '@heroicons/react/24/outline';

const Dashboard = () => {
  // Mock data - in real app, this would come from API
  const stats = [
    { name: 'Total Patients', value: '1,234', change: '+12%', changeType: 'increase', icon: UserGroupIcon },
    { name: 'MDM Predictions', value: '1,156', change: '+8%', changeType: 'increase', icon: ClipboardDocumentCheckIcon },
    { name: 'Validated Cases', value: '892', change: '+15%', changeType: 'increase', icon: CheckCircleIcon },
    { name: 'Accuracy Rate', value: '94.2%', change: '+2.1%', changeType: 'increase', icon: ChartBarIcon },
  ];

  const recentActivity = [
    { id: 1, action: 'New patient uploaded', patient: 'Patient #12345', time: '2 minutes ago', status: 'Processing' },
    { id: 2, action: 'MDM prediction completed', patient: 'Patient #12344', time: '5 minutes ago', status: 'Completed' },
    { id: 3, action: 'Feedback submitted', patient: 'Patient #12343', time: '12 minutes ago', status: 'Reviewed' },
    { id: 4, action: 'Batch processing started', patient: 'Batch #2024-001', time: '1 hour ago', status: 'In Progress' },
  ];

  const quickActions = [
    {
      name: 'Upload Patient Data',
      description: 'Upload Excel/CSV files for MDM prediction',
      href: '/patients',
      icon: DocumentArrowUpIcon,
      color: 'bg-blue-500',
    },
    {
      name: 'Review Predictions',
      description: 'Validate and provide feedback on MDM predictions',
      href: '/validation',
      icon: ClipboardDocumentCheckIcon,
      color: 'bg-green-500',
    },
    {
      name: 'View Analytics',
      description: 'Monitor system performance and accuracy trends',
      href: '/feedback',
      icon: ChartBarIcon,
      color: 'bg-purple-500',
    },
  ];

  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">
          MDM Level Prediction System
        </h1>
        <p className="text-gray-600 text-lg">
          AI-powered Medical Decision Making level prediction using GPT-5 and AMA 2023 guidelines
        </p>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {stats.map((stat) => (
          <div key={stat.name} className="bg-white rounded-lg shadow-sm border border-gray-200 p-6 card-hover">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <stat.icon className="h-8 w-8 text-medical-600" />
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">{stat.name}</p>
                <p className="text-2xl font-semibold text-gray-900">{stat.value}</p>
                <div className="flex items-center">
                  <span className={`text-sm ${
                    stat.changeType === 'increase' ? 'text-green-600' : 'text-red-600'
                  }`}>
                    {stat.change}
                  </span>
                  <span className="text-sm text-gray-500 ml-1">from last month</span>
                </div>
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Quick Actions */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
        <h2 className="text-xl font-semibold text-gray-900 mb-4">Quick Actions</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {quickActions.map((action) => (
            <Link
              key={action.name}
              to={action.href}
              className="group block p-6 border border-gray-200 rounded-lg hover:border-medical-300 hover:shadow-md transition-all duration-200"
            >
              <div className="flex items-center">
                <div className={`${action.color} p-3 rounded-lg group-hover:scale-110 transition-transform duration-200`}>
                  <action.icon className="h-6 w-6 text-white" />
                </div>
                <div className="ml-4">
                  <h3 className="text-lg font-medium text-gray-900 group-hover:text-medical-600 transition-colors duration-200">
                    {action.name}
                  </h3>
                  <p className="text-sm text-gray-600 mt-1">{action.description}</p>
                </div>
              </div>
            </Link>
          ))}
        </div>
      </div>

      {/* Recent Activity */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
        <h2 className="text-xl font-semibold text-gray-900 mb-4">Recent Activity</h2>
        <div className="space-y-4">
          {recentActivity.map((activity) => (
            <div key={activity.id} className="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
              <div className="flex items-center space-x-4">
                <div className="flex-shrink-0">
                  <ClockIcon className="h-5 w-5 text-gray-400" />
                </div>
                <div>
                  <p className="text-sm font-medium text-gray-900">{activity.action}</p>
                  <p className="text-sm text-gray-600">{activity.patient}</p>
                </div>
              </div>
              <div className="flex items-center space-x-2">
                <span className="text-sm text-gray-500">{activity.time}</span>
                <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
                  activity.status === 'Completed' ? 'bg-green-100 text-green-800' :
                  activity.status === 'Processing' ? 'bg-yellow-100 text-yellow-800' :
                  activity.status === 'In Progress' ? 'bg-blue-100 text-blue-800' :
                  'bg-gray-100 text-gray-800'
                }`}>
                  {activity.status}
                </span>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* System Status */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
        <h2 className="text-xl font-semibold text-gray-900 mb-4">System Status</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-gray-600">API Status</span>
              <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
                Operational
              </span>
            </div>
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-gray-600">Database</span>
              <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
                Connected
              </span>
            </div>
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-gray-600">LLM Service</span>
              <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800">
                Available
              </span>
            </div>
          </div>
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-gray-600">Last Model Update</span>
              <span className="text-sm text-gray-900">2 hours ago</span>
            </div>
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-gray-600">Prompt Version</span>
              <span className="text-sm text-gray-900">v2.1.0</span>
            </div>
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-gray-600">Uptime</span>
              <span className="text-sm text-gray-900">99.8%</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
