import React, { useState } from 'react';
import { 
  DocumentArrowUpIcon, 
  UserIcon, 
  CalendarIcon,
  ClipboardDocumentIcon,
  MagnifyingGlassIcon
} from '@heroicons/react/24/outline';

const PatientViewer = () => {
  const [selectedFile, setSelectedFile] = useState(null);
  const [uploading, setUploading] = useState(false);
  const [searchTerm, setSearchTerm] = useState('');

  // Mock patient data - in real app, this would come from API
  const patients = [
    {
      id: 1,
      guarantor_id: 'P001',
      dos: '2024-01-15',
      progress_notes: 'Patient presents with chest pain and shortness of breath...',
      assessment_and_plan: 'Acute coronary syndrome, rule out MI...',
      mdm_level: 'High',
      status: 'Predicted'
    },
    {
      id: 2,
      guarantor_id: 'P002',
      dos: '2024-01-14',
      progress_notes: 'Follow-up visit for diabetes management...',
      assessment_and_plan: 'Stable diabetes, continue current regimen...',
      mdm_level: 'Moderate',
      status: 'Validated'
    },
    {
      id: 3,
      guarantor_id: 'P003',
      dos: '2024-01-13',
      progress_notes: 'Annual physical examination...',
      assessment_and_plan: 'Healthy patient, no concerns...',
      mdm_level: 'Low',
      status: 'Predicted'
    }
  ];

  const handleFileSelect = (event) => {
    const file = event.target.files[0];
    if (file && (file.type === 'text/csv' || file.name.endsWith('.xlsx') || file.name.endsWith('.xls'))) {
      setSelectedFile(file);
    } else {
      alert('Please select a valid CSV or Excel file');
    }
  };

  const handleUpload = async () => {
    if (!selectedFile) return;

    setUploading(true);
    // TODO: Implement file upload to backend
    setTimeout(() => {
      setUploading(false);
      alert('File uploaded successfully!');
      setSelectedFile(null);
    }, 2000);
  };

  const filteredPatients = patients.filter(patient =>
    patient.guarantor_id.toLowerCase().includes(searchTerm.toLowerCase()) ||
    patient.progress_notes.toLowerCase().includes(searchTerm.toLowerCase())
  );

  const getMDMLevelColor = (level) => {
    switch (level.toLowerCase()) {
      case 'minimal': return 'mdm-minimal';
      case 'low': return 'mdm-low';
      case 'moderate': return 'mdm-moderate';
      case 'high': return 'mdm-high';
      default: return 'bg-gray-100 text-gray-800';
    }
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'Predicted': return 'bg-blue-100 text-blue-800';
      case 'Validated': return 'bg-green-100 text-green-800';
      case 'Pending': return 'bg-yellow-100 text-yellow-800';
      default: return 'bg-gray-100 text-gray-800';
    }
  };

  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Patient Management</h1>
        <p className="text-gray-600">
          Upload patient data and view MDM predictions
        </p>
      </div>

      {/* File Upload Section */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
        <h2 className="text-xl font-semibold text-gray-900 mb-4">Upload Patient Data</h2>
        <div className="border-2 border-dashed border-gray-300 rounded-lg p-8 text-center">
          <DocumentArrowUpIcon className="mx-auto h-12 w-12 text-gray-400" />
          <div className="mt-4">
            <label htmlFor="file-upload" className="cursor-pointer">
              <span className="mt-2 block text-sm font-medium text-gray-900">
                {selectedFile ? selectedFile.name : 'Drop files here or click to upload'}
              </span>
              <span className="mt-1 block text-xs text-gray-500">
                CSV, Excel (.xlsx, .xls) up to 10MB
              </span>
            </label>
            <input
              id="file-upload"
              name="file-upload"
              type="file"
              className="sr-only"
              accept=".csv,.xlsx,.xls"
              onChange={handleFileSelect}
            />
          </div>
          {selectedFile && (
            <div className="mt-4">
              <button
                onClick={handleUpload}
                disabled={uploading}
                className="btn-primary disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {uploading ? 'Uploading...' : 'Upload File'}
              </button>
            </div>
          )}
        </div>
      </div>

      {/* Search and Filter */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
        <div className="flex flex-col sm:flex-row gap-4 items-center justify-between">
          <div className="relative flex-1 max-w-md">
            <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
              <MagnifyingGlassIcon className="h-5 w-5 text-gray-400" />
            </div>
            <input
              type="text"
              placeholder="Search patients by ID or notes..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="block w-full pl-10 pr-3 py-2 border border-gray-300 rounded-md leading-5 bg-white placeholder-gray-500 focus:outline-none focus:placeholder-gray-400 focus:ring-1 focus:ring-medical-500 focus:border-medical-500 sm:text-sm"
            />
          </div>
          <div className="flex gap-2">
            <select className="border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-1 focus:ring-medical-500 focus:border-medical-500">
              <option>All MDM Levels</option>
              <option>Minimal</option>
              <option>Low</option>
              <option>Moderate</option>
              <option>High</option>
            </select>
            <select className="border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-1 focus:ring-medical-500 focus:border-medical-500">
              <option>All Statuses</option>
              <option>Predicted</option>
              <option>Validated</option>
              <option>Pending</option>
            </select>
          </div>
        </div>
      </div>

      {/* Patient List */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200">
        <div className="px-6 py-4 border-b border-gray-200">
          <h2 className="text-lg font-medium text-gray-900">Patients ({filteredPatients.length})</h2>
        </div>
        <div className="divide-y divide-gray-200">
          {filteredPatients.map((patient) => (
            <div key={patient.id} className="p-6 hover:bg-gray-50 transition-colors duration-200">
              <div className="flex items-start justify-between">
                <div className="flex-1">
                  <div className="flex items-center space-x-3 mb-3">
                    <div className="flex items-center space-x-2">
                      <UserIcon className="h-5 w-5 text-gray-400" />
                      <span className="text-lg font-medium text-gray-900">{patient.guarantor_id}</span>
                    </div>
                    <div className="flex items-center space-x-2">
                      <CalendarIcon className="h-4 w-4 text-gray-400" />
                      <span className="text-sm text-gray-600">{patient.dos}</span>
                    </div>
                    <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${getMDMLevelColor(patient.mdm_level)}`}>
                      {patient.mdm_level}
                    </span>
                    <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${getStatusColor(patient.status)}`}>
                      {patient.status}
                    </span>
                  </div>
                  
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    <div>
                      <h4 className="text-sm font-medium text-gray-900 mb-2 flex items-center">
                        <ClipboardDocumentIcon className="h-4 w-4 mr-2" />
                        Progress Notes
                      </h4>
                      <p className="text-sm text-gray-600 line-clamp-3">
                        {patient.progress_notes}
                      </p>
                    </div>
                    <div>
                      <h4 className="text-sm font-medium text-gray-900 mb-2">Assessment & Plan</h4>
                      <p className="text-sm text-gray-600 line-clamp-3">
                        {patient.assessment_and_plan}
                      </p>
                    </div>
                  </div>
                </div>
                
                <div className="ml-6 flex flex-col space-y-2">
                  <button className="btn-primary text-sm">
                    View Details
                  </button>
                  <button className="btn-secondary text-sm">
                    Edit
                  </button>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Pagination */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 px-6 py-4">
        <div className="flex items-center justify-between">
          <div className="text-sm text-gray-700">
            Showing <span className="font-medium">1</span> to <span className="font-medium">{filteredPatients.length}</span> of{' '}
            <span className="font-medium">{patients.length}</span> results
          </div>
          <div className="flex space-x-2">
            <button className="px-3 py-2 text-sm font-medium text-gray-500 bg-white border border-gray-300 rounded-md hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed" disabled>
              Previous
            </button>
            <button className="px-3 py-2 text-sm font-medium text-gray-500 bg-white border border-gray-300 rounded-md hover:bg-gray-50">
              Next
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default PatientViewer;
