import React, { useState, useEffect } from 'react';
import { endpoints } from '../api/client';

const PestForm = ({ imagePath, onSubmit }) => {
  const [formData, setFormData] = useState({
    count: '',
    crop_id: '',
    growth_stage_id: '',
  });

  const [crops, setCrops] = useState([]);
  const [stages, setStages] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadData = async () => {
      try {
        const [cropsRes, stagesRes] = await Promise.all([
          endpoints.getCrops(),
          endpoints.getGrowthStages(),
        ]);
        setCrops(cropsRes.data);
        setStages(stagesRes.data);
      } catch (err) {
        console.error('Failed to load form data:', err);
      } finally {
        setLoading(false);
      }
    };

    loadData();
  }, []);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit(formData);
  };

  if (loading) return <div className="p-4">Loading...</div>;

  return (
    <form onSubmit={handleSubmit} className="space-y-4 mt-6">
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-1">
          Insect Count (per trap/plant)
        </label>
        <input
          type="number"
          name="count"
          value={formData.count}
          onChange={handleChange}
          required
          min="1"
          className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-pest-500"
          placeholder="e.g., 5"
        />
      </div>

      <div>
        <label className="block text-sm font-medium text-gray-700 mb-1">
          Crop Type
        </label>
        <select
          name="crop_id"
          value={formData.crop_id}
          onChange={handleChange}
          required
          className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-pest-500"
        >
          <option value="">Select a crop...</option>
          {crops.map((crop) => (
            <option key={crop.id} value={crop.id}>
              {crop.name}
            </option>
          ))}
        </select>
      </div>

      <div>
        <label className="block text-sm font-medium text-gray-700 mb-1">
          Growth Stage
        </label>
        <select
          name="growth_stage_id"
          value={formData.growth_stage_id}
          onChange={handleChange}
          required
          className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-pest-500"
        >
          <option value="">Select a stage...</option>
          {stages.map((stage) => (
            <option key={stage.id} value={stage.id}>
              {stage.name}
            </option>
          ))}
        </select>
      </div>

      <button
        type="submit"
        className="w-full bg-pest-600 hover:bg-pest-700 text-white font-bold py-2 px-4 rounded-md transition"
      >
        Generate Report
      </button>
    </form>
  );
};

export default PestForm;
