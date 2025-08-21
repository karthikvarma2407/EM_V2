import React, { useState } from 'react';
import { 
  ChartBarIcon, 
  ArrowTrendingUpIcon, 
  ExclamationTriangleIcon,
  CheckCircleIcon,
  ClockIcon,
  UserGroupIcon
} from '@heroicons/react/24/outline';

const FeedbackDashboard = () => {
  const [timeRange, setTimeRange] = useState('30d');

  // Mock data - in real app, this would come from API
  const accuracyData = {
    '7d': 92.5,
    '30d': 94.2,
    '90d': 95.8,
    '1y': 96.1
  };

  const mdmLevelDistribution = [
    { level: 'Minimal', count: 156, percentage: 12.7, color: 'bg-green-500' },
    { level: 'Low', count: 342, percentage: 27.8, color: 'bg-blue-500' },
    { level: 'Moderate', count: 489, percentage: 39.7, color: 'bg-yellow-500' },
    { level: 'High', count: 247, percentage: 20.0, color: 'bg-red-500' }
  ];



  const commonDiscrepancies = [
    { 
      element: 'Problems', 
      ai_level: 'Moderate', 
      human_level: 'High', 
      count: 23, 
      percentage: 15.2 
    },
    { 
      element: 'Data', 
      ai_level: 'Low', 
      human_level: 'Moderate', 
      count: 18, 
      percentage: 11.9 
    },
    { 
      element: 'Risk', 
      ai_level: 'Moderate', 
      human_level: 'High', 
      count: 15, 
      percentage: 9.9 
    },
    { 
      element: 'Problems', 
      ai_level: 'Low', 
      human_level: 'Moderate', 
      count: 12, 
      percentage: 7.9 
    }
  ];

  const recentValidations = [
    { id: 1, patient: 'P001', validator: 'Dr. Smith', timestamp: '2 hours ago', accuracy: 'Correct' },
    { id: 2, patient: 'P002', validator: 'Dr. Johnson', timestamp: '3 hours ago', accuracy: 'Correct' },
    { id: 3, patient: 'P003', validator: 'Dr. Williams', timestamp: '4 hours ago', accuracy: 'Incorrect' },
    { id: 4, patient: 'P004', validator: 'Dr. Brown', timestamp: '5 hours ago', accuracy: 'Correct' },
    { id: 5, patient: 'P005', validator: 'Dr. Davis', timestamp: '6 hours ago', accuracy: 'Correct' }
  ];

  const getAccuracyColor = (accuracy) => {
    if (accuracy >= 95) return 'text-green-600';
    if (accuracy >= 90) return 'text-yellow-600';
    return 'text-red-600';
  };

  const getAccuracyIcon = (accuracy) => {
    if (accuracy >= 95) return <CheckCircleIcon className="h-5 w-5 text-green-500" />;
    if (accuracy >= 90) return <ExclamationTriangleIcon className="h-5 w-5 text-yellow-500" />;
    return <ExclamationTriangleIcon className="h-5 w-5 text-red-500" />;
  };

  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Feedback Dashboard</h1>
        <p className="text-gray-600">
          Monitor system performance, accuracy trends, and validation analytics
        </p>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
          <div className="flex items-center">
            <div className="flex-shrink-0">
              <ChartBarIcon className="h-8 w-8 text-medical-600" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Overall Accuracy</p>
              <p className={`text-2xl font-semibold ${getAccuracyColor(accuracyData[timeRange])}`}>
                {accuracyData[timeRange]}%
              </p>
              <div className="flex items-center">
                {getAccuracyIcon(accuracyData[timeRange])}
                <span className="text-sm text-gray-500 ml-1">Last {timeRange}</span>
              </div>
            </div>
          </div>
        </div>

        <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
          <div className="flex items-center">
            <div className="flex-shrink-0">
              <UserGroupIcon className="h-8 w-8 text-blue-600" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Total Validations</p>
              <p className="text-2xl font-semibold text-gray-900">1,234</p>
              <p className="text-sm text-green-600">+15% from last month</p>
            </div>
          </div>
        </div>

        <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
          <div className="flex items-center">
            <div className="flex-shrink-0">
              <CheckCircleIcon className="h-8 w-8 text-green-600" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Correct Predictions</p>
              <p className="text-2xl font-semibold text-gray-900">1,156</p>
              <p className="text-sm text-green-600">93.7% success rate</p>
            </div>
          </div>
        </div>

        <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
          <div className="flex items-center">
            <div className="flex-shrink-0">
              <ClockIcon className="h-8 w-8 text-yellow-600" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">Avg Response Time</p>
              <p className="text-2xl font-semibold text-gray-900">2.3s</p>
              <p className="text-sm text-green-600">-0.5s from last week</p>
            </div>
          </div>
        </div>
      </div>

      {/* Time Range Selector */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-lg font-medium text-gray-900">Performance Metrics</h2>
          <div className="flex space-x-2">
            {['7d', '30d', '90d', '1y'].map((range) => (
              <button
                key={range}
                onClick={() => setTimeRange(range)}
                className={`px-3 py-2 text-sm font-medium rounded-md transition-colors duration-200 ${
                  timeRange === range
                    ? 'bg-medical-600 text-white'
                    : 'text-gray-600 hover:text-medical-600 hover:bg-medical-50'
                }`}
              >
                {range}
              </button>
            ))}
          </div>
        </div>

        {/* Accuracy Chart Placeholder */}
        <div className="h-64 bg-gray-50 rounded-lg flex items-center justify-center">
          <div className="text-center">
            <ChartBarIcon className="h-12 w-12 text-gray-400 mx-auto mb-2" />
            <p className="text-gray-600">Accuracy trend chart for {timeRange}</p>
            <p className="text-sm text-gray-500">Current: {accuracyData[timeRange]}%</p>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* MDM Level Distribution */}
        <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
          <h2 className="text-lg font-medium text-gray-900 mb-4">MDM Level Distribution</h2>
          <div className="space-y-4">
            {mdmLevelDistribution.map((item) => (
              <div key={item.level} className="flex items-center justify-between">
                <div className="flex items-center space-x-3">
                  <div className={`w-4 h-4 rounded-full ${item.color}`}></div>
                  <span className="text-sm font-medium text-gray-900">{item.level}</span>
                </div>
                <div className="text-right">
                  <p className="text-sm font-medium text-gray-900">{item.count}</p>
                  <p className="text-xs text-gray-500">{item.percentage}%</p>
                </div>
              </div>
            ))}
          </div>
          <div className="mt-4 pt-4 border-t border-gray-200">
            <div className="flex justify-between text-sm">
              <span className="text-gray-600">Total:</span>
              <span className="font-medium text-gray-900">1,234</span>
            </div>
          </div>
        </div>

        {/* Common Discrepancies */}
        <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
          <h2 className="text-lg font-medium text-gray-900 mb-4">Common Discrepancies</h2>
          <div className="space-y-4">
            {commonDiscrepancies.map((discrepancy, index) => (
              <div key={index} className="p-3 bg-red-50 rounded-lg border border-red-200">
                <div className="flex items-center justify-between mb-2">
                  <span className="text-sm font-medium text-red-800">{discrepancy.element}</span>
                  <span className="text-xs text-red-600">{discrepancy.count} cases</span>
                </div>
                <div className="flex items-center space-x-2 text-sm">
                  <span className="text-gray-600">AI:</span>
                  <span className="font-medium text-gray-900">{discrepancy.ai_level}</span>
                  <span className="text-gray-400">→</span>
                  <span className="text-gray-600">Human:</span>
                  <span className="font-medium text-gray-900">{discrepancy.human_level}</span>
                </div>
                <div className="mt-2">
                  <div className="w-full bg-red-200 rounded-full h-2">
                    <div 
                      className="bg-red-600 h-2 rounded-full" 
                      style={{ width: `${discrepancy.percentage}%` }}
                    ></div>
                  </div>
                  <p className="text-xs text-red-600 mt-1">{discrepancy.percentage}% of discrepancies</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Recent Validations */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200">
        <div className="px-6 py-4 border-b border-gray-200">
          <h2 className="text-lg font-medium text-gray-900">Recent Validations</h2>
        </div>
        <div className="divide-y divide-gray-200">
          {recentValidations.map((validation) => (
            <div key={validation.id} className="px-6 py-4 hover:bg-gray-50 transition-colors duration-200">
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-4">
                  <div className="flex items-center space-x-2">
                    <span className="text-sm font-medium text-gray-900">{validation.patient}</span>
                    <span className="text-sm text-gray-500">by {validation.validator}</span>
                  </div>
                  <span className="text-sm text-gray-500">{validation.timestamp}</span>
                </div>
                <div className="flex items-center space-x-2">
                  <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
                    validation.accuracy === 'Correct' 
                      ? 'bg-green-100 text-green-800' 
                      : 'bg-red-100 text-red-800'
                  }`}>
                    {validation.accuracy === 'Correct' ? (
                      <CheckCircleIcon className="h-3 w-3 mr-1" />
                    ) : (
                      <ExclamationTriangleIcon className="h-3 w-3 mr-1" />
                    )}
                    {validation.accuracy}
                  </span>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* System Recommendations */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
        <h2 className="text-lg font-medium text-gray-900 mb-4">System Recommendations</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div className="p-4 bg-blue-50 rounded-lg border border-blue-200">
            <div className="flex items-start space-x-3">
              <ArrowTrendingUpIcon className="h-6 w-6 text-blue-600 mt-0.5" />
              <div>
                <h4 className="text-sm font-medium text-blue-900">Prompt Optimization</h4>
                <p className="text-sm text-blue-700 mt-1">
                  Consider updating the prompt template to address common discrepancies in Problems element classification.
                </p>
              </div>
            </div>
          </div>
          
          <div className="p-4 bg-green-50 rounded-lg border border-green-200">
            <div className="flex items-start space-x-3">
              <CheckCircleIcon className="h-6 w-6 text-green-600 mt-0.5" />
              <div>
                <h4 className="text-sm font-medium text-green-900">Performance Stable</h4>
                <p className="text-sm text-green-700 mt-1">
                  System accuracy is above target threshold. Continue monitoring for any degradation.
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default FeedbackDashboard;
