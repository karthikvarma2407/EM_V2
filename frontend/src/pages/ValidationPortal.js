import React, { useState } from 'react';
import { 
  ClipboardDocumentCheckIcon, 
  XCircleIcon,
  InformationCircleIcon
} from '@heroicons/react/24/outline';

const ValidationPortal = () => {
  const [selectedPatient, setSelectedPatient] = useState(null);
  const [feedback, setFeedback] = useState({
    problems_level: '',
    data_level: '',
    risk_level: '',
    final_level: '',
    comment: ''
  });

  // Mock data - in real app, this would come from API
  const patients = [
    {
      id: 1,
      guarantor_id: 'P001',
      dos: '2024-01-15',
      progress_notes: 'Patient presents with chest pain and shortness of breath. History of hypertension and diabetes. EKG shows ST elevation. Troponin elevated to 2.5 ng/mL.',
      assessment_and_plan: 'Acute coronary syndrome, rule out MI. Admit to cardiac unit. Start aspirin, clopidogrel, and heparin. Schedule cardiac catheterization.',
      mdm_prediction: {
        problems: {
          level: 'High',
          justification: 'Multiple chronic illnesses (hypertension, diabetes) with acute life-threatening condition (ACS/MI)',
          guideline_reference: 'AMA MDM Table 1, 2023'
        },
        data: {
          level: 'High',
          justification: 'EKG, troponin lab results, multiple chronic conditions reviewed',
          guideline_reference: 'AMA MDM Table 2, 2023'
        },
        risk: {
          level: 'High',
          justification: 'High risk of mortality from ACS/MI, requires immediate intervention',
          guideline_reference: 'AMA MDM Table 3, 2023'
        },
        final_mdm: {
          level: 'High',
          justification: 'All three elements are High level',
          guideline_reference: 'AMA 2023 MDM Scoring Rules'
        }
      }
    },
    {
      id: 2,
      guarantor_id: 'P002',
      dos: '2024-01-14',
      progress_notes: 'Follow-up visit for diabetes management. Blood glucose 180 mg/dL. HbA1c 7.2%. No new symptoms.',
      assessment_and_plan: 'Stable diabetes, continue current regimen. Adjust insulin dosage. Follow up in 3 months.',
      mdm_prediction: {
        problems: {
          level: 'Moderate',
          justification: 'One chronic illness with moderate exacerbation',
          guideline_reference: 'AMA MDM Table 1, 2023'
        },
        data: {
          level: 'Low',
          justification: 'Basic lab results reviewed (glucose, HbA1c)',
          guideline_reference: 'AMA MDM Table 2, 2023'
        },
        risk: {
          level: 'Moderate',
          justification: 'Moderate risk from diabetes complications',
          guideline_reference: 'AMA MDM Table 3, 2023'
        },
        final_mdm: {
          level: 'Moderate',
          justification: '2 of 3 elements are Moderate level',
          guideline_reference: 'AMA 2023 MDM Scoring Rules'
        }
      }
    }
  ];

  const handlePatientSelect = (patient) => {
    setSelectedPatient(patient);
    setFeedback({
      problems_level: '',
      data_level: '',
      risk_level: '',
      final_level: '',
      comment: ''
    });
  };

  const handleFeedbackChange = (field, value) => {
    setFeedback(prev => ({
      ...prev,
      [field]: value
    }));
  };

  const handleSubmitFeedback = () => {
    // TODO: Submit feedback to backend
    console.log('Feedback submitted:', feedback);
    alert('Feedback submitted successfully!');
    setSelectedPatient(null);
    setFeedback({
      problems_level: '',
      data_level: '',
      risk_level: '',
      final_level: '',
      comment: ''
    });
  };

  const getMDMLevelColor = (level) => {
    switch (level.toLowerCase()) {
      case 'minimal': return 'mdm-minimal';
      case 'low': return 'mdm-low';
      case 'moderate': return 'mdm-moderate';
      case 'high': return 'mdm-high';
      default: return 'bg-gray-100 text-gray-800';
    }
  };

  const renderMDMElement = (element, title, fieldName) => (
    <div className="bg-gray-50 rounded-lg p-4">
      <h4 className="text-sm font-medium text-gray-900 mb-3">{title}</h4>
      
      {/* AI Prediction */}
      <div className="mb-4">
        <div className="flex items-center justify-between mb-2">
          <span className="text-xs font-medium text-gray-600">AI Prediction</span>
          <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${getMDMLevelColor(element.level)}`}>
            {element.level}
          </span>
        </div>
        <p className="text-sm text-gray-700 mb-2">{element.justification}</p>
        <p className="text-xs text-gray-500">{element.guideline_reference}</p>
      </div>

      {/* Human Validation */}
      <div>
        <label className="block text-xs font-medium text-gray-700 mb-2">
          Corrected Level
        </label>
        <select
          value={feedback[fieldName]}
          onChange={(e) => handleFeedbackChange(fieldName, e.target.value)}
          className="w-full border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-1 focus:ring-medical-500 focus:border-medical-500"
        >
          <option value="">Select level</option>
          <option value="Minimal">Minimal</option>
          <option value="Low">Low</option>
          <option value="Moderate">Moderate</option>
          <option value="High">High</option>
        </select>
      </div>
    </div>
  );

  return (
    <div className="space-y-8">
      {/* Header */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Validation Portal</h1>
        <p className="text-gray-600">
          Review and validate AI-generated MDM predictions with human expertise
        </p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Patient List */}
        <div className="lg:col-span-1">
          <div className="bg-white rounded-lg shadow-sm border border-gray-200">
            <div className="px-6 py-4 border-b border-gray-200">
              <h2 className="text-lg font-medium text-gray-900">Pending Validation</h2>
              <p className="text-sm text-gray-600 mt-1">{patients.length} patients</p>
            </div>
            <div className="divide-y divide-gray-200 max-h-96 overflow-y-auto">
              {patients.map((patient) => (
                <div
                  key={patient.id}
                  onClick={() => handlePatientSelect(patient)}
                  className={`p-4 cursor-pointer transition-colors duration-200 ${
                    selectedPatient?.id === patient.id
                      ? 'bg-medical-50 border-r-2 border-medical-600'
                      : 'hover:bg-gray-50'
                  }`}
                >
                  <div className="flex items-center justify-between mb-2">
                    <span className="font-medium text-gray-900">{patient.guarantor_id}</span>
                    <span className={`inline-flex items-center px-2 py-1 rounded-full text-xs font-medium ${getMDMLevelColor(patient.mdm_prediction.final_mdm.level)}`}>
                      {patient.mdm_prediction.final_mdm.level}
                    </span>
                  </div>
                  <p className="text-sm text-gray-600 line-clamp-2">{patient.progress_notes}</p>
                  <p className="text-xs text-gray-500 mt-2">{patient.dos}</p>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Validation Panel */}
        <div className="lg:col-span-2">
          {selectedPatient ? (
            <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
              <div className="flex items-center justify-between mb-6">
                <div>
                  <h2 className="text-xl font-semibold text-gray-900">
                    Patient {selectedPatient.guarantor_id}
                  </h2>
                  <p className="text-sm text-gray-600">Date of Service: {selectedPatient.dos}</p>
                </div>
                <button
                  onClick={() => setSelectedPatient(null)}
                  className="text-gray-400 hover:text-gray-600"
                >
                  <XCircleIcon className="h-6 w-6" />
                </button>
              </div>

              {/* Patient Information */}
              <div className="mb-6">
                <h3 className="text-lg font-medium text-gray-900 mb-3">Patient Information</h3>
                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                  <div>
                    <h4 className="text-sm font-medium text-gray-700 mb-2">Progress Notes</h4>
                    <p className="text-sm text-gray-600 bg-gray-50 p-3 rounded-md">
                      {selectedPatient.progress_notes}
                    </p>
                  </div>
                  <div>
                    <h4 className="text-sm font-medium text-gray-700 mb-2">Assessment & Plan</h4>
                    <p className="text-sm text-gray-600 bg-gray-50 p-3 rounded-md">
                      {selectedPatient.assessment_and_plan}
                    </p>
                  </div>
                </div>
              </div>

              {/* MDM Validation */}
              <div className="mb-6">
                <h3 className="text-lg font-medium text-gray-900 mb-4">MDM Level Validation</h3>
                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                  {renderMDMElement(selectedPatient.mdm_prediction.problems, 'Problems', 'problems_level')}
                  {renderMDMElement(selectedPatient.mdm_prediction.data, 'Data', 'data_level')}
                  {renderMDMElement(selectedPatient.mdm_prediction.risk, 'Risk', 'risk_level')}
                  {renderMDMElement(selectedPatient.mdm_prediction.final_mdm, 'Final MDM', 'final_level')}
                </div>
              </div>

              {/* Feedback Comment */}
              <div className="mb-6">
                <label className="block text-sm font-medium text-gray-700 mb-2">
                  Additional Comments
                </label>
                <textarea
                  value={feedback.comment}
                  onChange={(e) => handleFeedbackChange('comment', e.target.value)}
                  rows={3}
                  className="w-full border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-1 focus:ring-medical-500 focus:border-medical-500"
                  placeholder="Provide additional feedback or justification for corrections..."
                />
              </div>

              {/* Submit Button */}
              <div className="flex justify-end space-x-3">
                <button
                  onClick={() => setSelectedPatient(null)}
                  className="btn-secondary"
                >
                  Cancel
                </button>
                <button
                  onClick={handleSubmitFeedback}
                  className="btn-primary"
                >
                  Submit Feedback
                </button>
              </div>
            </div>
          ) : (
            <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-12 text-center">
              <ClipboardDocumentCheckIcon className="mx-auto h-12 w-12 text-gray-400 mb-4" />
              <h3 className="text-lg font-medium text-gray-900 mb-2">No Patient Selected</h3>
              <p className="text-gray-600">
                Select a patient from the list to begin validation
              </p>
            </div>
          )}
        </div>
      </div>

      {/* Validation Guidelines */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6">
        <h2 className="text-lg font-medium text-gray-900 mb-4">Validation Guidelines</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="flex items-start space-x-3">
            <InformationCircleIcon className="h-6 w-6 text-blue-500 mt-0.5" />
            <div>
              <h4 className="text-sm font-medium text-gray-900">Problems Element</h4>
              <p className="text-sm text-gray-600 mt-1">
                Evaluate the number and complexity of problems addressed during the encounter
              </p>
            </div>
          </div>
          <div className="flex items-start space-x-3">
            <InformationCircleIcon className="h-6 w-6 text-blue-500 mt-0.5" />
            <div>
              <h4 className="text-sm font-medium text-gray-900">Data Element</h4>
              <p className="text-sm text-gray-600 mt-1">
                Assess the amount and complexity of data reviewed and analyzed
              </p>
            </div>
          </div>
          <div className="flex items-start space-x-3">
            <InformationCircleIcon className="h-6 w-6 text-blue-500 mt-0.5" />
            <div>
              <h4 className="text-sm font-medium text-gray-900">Risk Element</h4>
              <p className="text-sm text-gray-600 mt-1">
                Consider the risk of complications and morbidity/mortality of management
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ValidationPortal;
