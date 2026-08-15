import React, { useState, useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import { endpoints } from '../api/client';

const ImageUpload = ({ onImageUploaded }) => {
  const [uploading, setUploading] = useState(false);
  const [preview, setPreview] = useState(null);
  const [error, setError] = useState(null);

  const onDrop = useCallback(
    async (acceptedFiles) => {
      if (!acceptedFiles || acceptedFiles.length === 0) {
        return;
      }

      const file = acceptedFiles[0];

      setError(null);
      setUploading(true);

      try {
        // =====================================================
        // CREATE LOCAL PREVIEW
        // =====================================================

        const reader = new FileReader();

        reader.onload = (event) => {
          setPreview(event.target.result);
        };

        reader.readAsDataURL(file);

        // =====================================================
        // UPLOAD IMAGE TO BACKEND
        // =====================================================

        const response = await endpoints.uploadImage(file);

        console.log('Image upload response:', response.data);

        // =====================================================
        // IMPORTANT
        //
        // Keep the original browser File object.
        // It will later be sent to /predictions/analyze.
        // =====================================================

        onImageUploaded({
          ...response.data,
          file: file,
        });
      } catch (err) {
        console.error('Image upload failed:', err);

        const message =
          err.response?.data?.detail ||
          err.message ||
          'Image upload failed';

        setError(message);
      } finally {
        setUploading(false);
      }
    },
    [onImageUploaded]
  );

  const {
    getRootProps,
    getInputProps,
    isDragActive,
  } = useDropzone({
    onDrop,

    accept: {
      'image/jpeg': ['.jpg', '.jpeg'],
      'image/png': ['.png'],
    },

    multiple: false,

    maxFiles: 1,
  });

  return (
    <div className="w-full">

      {/* =====================================================
          UPLOAD AREA
      ===================================================== */}

      <div
        {...getRootProps()}
        className={`
          border-2
          border-dashed
          rounded-lg
          p-8
          text-center
          cursor-pointer
          transition
          ${
            isDragActive
              ? 'border-pest-500 bg-pest-50'
              : 'border-gray-300 hover:border-pest-400'
          }
        `}
      >

        <input {...getInputProps()} />

        {uploading ? (
          <div>
            <p className="text-gray-700 font-semibold">
              Uploading image...
            </p>

            <p className="text-gray-500 text-sm mt-2">
              Please wait
            </p>
          </div>
        ) : (
          <>
            <p className="text-gray-700 font-semibold">
              {isDragActive
                ? 'Drop the insect image here'
                : 'Drop your insect image here, or click to select'}
            </p>

            <p className="text-gray-500 text-sm mt-2">
              Supported formats: JPG, JPEG, PNG
            </p>

            <p className="text-gray-400 text-xs mt-2">
              Upload a clear image of the trapped insect
            </p>
          </>
        )}

      </div>

      {/* =====================================================
          IMAGE PREVIEW
      ===================================================== */}

      {preview && (
        <div className="mt-6">

          <p className="text-sm font-semibold text-gray-700 mb-2">
            Selected Image
          </p>

          <div className="flex justify-center">

            <img
              src={preview}
              alt="Uploaded insect preview"
              className="max-w-sm max-h-80 rounded-lg shadow-md object-contain"
            />

          </div>

        </div>
      )}

      {/* =====================================================
          ERROR
      ===================================================== */}

      {error && (
        <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded-lg">

          <p className="text-red-800 font-semibold">
            Upload Error
          </p>

          <p className="text-red-700 text-sm mt-1">
            {error}
          </p>

        </div>
      )}

    </div>
  );
};

export default ImageUpload;