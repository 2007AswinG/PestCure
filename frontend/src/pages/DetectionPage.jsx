import React, { useState } from 'react';

import ImageUpload from '../components/ImageUpload';
import PestForm from '../components/PestForm';
import Report from '../components/Report';

import { endpoints } from '../api/client';

const DetectionPage = () => {

  // =========================================================
  // PAGE STATE
  // =========================================================

  const [step, setStep] = useState('upload');

  const [uploadedImage, setUploadedImage] = useState(null);

  const [detectionResult, setDetectionResult] = useState(null);

  const [report, setReport] = useState(null);

  const [loading, setLoading] = useState(false);

  const [error, setError] = useState(null);


  // =========================================================
  // STEP 1
  // IMAGE UPLOADED
  // =========================================================

  const handleImageUploaded = (data) => {

    console.log('Uploaded image data:', data);

    setUploadedImage(data);

    /*
     * Some versions of the backend may return detection
     * information during image upload.
     *
     * It is optional here because the complete analysis
     * will happen after the farmer submits the form.
     */

    setDetectionResult(data?.detection || null);

    setError(null);

    setStep('form');
  };


  // =========================================================
  // STEP 2
  // FARMER SUBMITS COUNT/CROP/GROWTH STAGE
  // =========================================================

  const handleFormSubmit = async (formData) => {

    setLoading(true);

    setError(null);

    try {

      // -----------------------------------------------------
      // Validate image
      // -----------------------------------------------------

      if (!uploadedImage?.file) {
        throw new Error(
          'The uploaded image is missing. Please upload the image again.'
        );
      }


      // -----------------------------------------------------
      // Validate insect count
      // -----------------------------------------------------

      const count = Number(formData.count);

      if (!Number.isInteger(count) || count < 1) {
        throw new Error(
          'Please enter a valid insect count.'
        );
      }


      // -----------------------------------------------------
      // Validate crop
      // -----------------------------------------------------

      const cropId = Number(formData.crop_id);

      if (!Number.isInteger(cropId) || cropId < 1) {
        throw new Error(
          'Please select a valid crop.'
        );
      }


      // -----------------------------------------------------
      // Validate growth stage
      // -----------------------------------------------------

      const growthStageId = Number(
        formData.growth_stage_id
      );

      if (
        !Number.isInteger(growthStageId) ||
        growthStageId < 1
      ) {
        throw new Error(
          'Please select a valid growth stage.'
        );
      }


      console.log(
        'Sending complete pest analysis:',
        {
          count,
          cropId,
          growthStageId,
          fileName: uploadedImage.file.name,
        }
      );


      // =====================================================
      // CALL COMPLETE AI ANALYSIS ENDPOINT
      // =====================================================

      const response = await endpoints.analyzePest(
        uploadedImage.file,
        count,
        cropId,
        growthStageId
      );


      console.log(
        'AI analysis response:',
        response.data
      );


      // =====================================================
      // SAVE REPORT
      // =====================================================

      setReport(response.data);

      setStep('report');

    } catch (err) {

      console.error(
        'Pest analysis failed:',
        err
      );


      // FastAPI validation errors normally arrive here
      // as response.data.detail

      let message =
        err.response?.data?.detail ||
        err.message ||
        'Failed to generate pest report.';


      // If FastAPI returned an array of validation errors
      if (Array.isArray(message)) {

        message = message
          .map((item) => {
            return item.msg || JSON.stringify(item);
          })
          .join(', ');
      }


      setError(message);

    } finally {

      setLoading(false);

    }
  };


  // =========================================================
  // RESET APPLICATION
  // =========================================================

  const handleReset = () => {

    setStep('upload');

    setUploadedImage(null);

    setDetectionResult(null);

    setReport(null);

    setError(null);

    setLoading(false);
  };


  // =========================================================
  // BACK TO UPLOAD
  // =========================================================

  const handleBack = () => {

    if (loading) {
      return;
    }

    setStep('upload');

    setError(null);

  };


  // =========================================================
  // RENDER
  // =========================================================

  return (

    <div className="min-h-screen bg-gradient-to-br from-pest-50 to-green-50 py-12 px-4 sm:px-6 lg:px-8">

      <div className="max-w-3xl mx-auto">


        {/* =================================================
            HEADER
        ================================================= */}

        <div className="text-center mb-8">

          <h1 className="text-4xl font-bold text-gray-900 mb-2">
            🐛 PESTCURE
          </h1>

          <p className="text-xl text-gray-600">
            AI-Powered Pest Detection & Management
          </p>

        </div>


        {/* =================================================
            PROGRESS INDICATOR
        ================================================= */}

        <div className="flex justify-center items-center space-x-4 mb-8">

          {/* STEP 1 */}

          <div
            className={`
              w-8
              h-8
              rounded-full
              flex
              items-center
              justify-center
              font-bold
              text-white
              ${
                step === 'upload' ||
                step === 'form' ||
                step === 'report'
                  ? 'bg-pest-600'
                  : 'bg-gray-300'
              }
            `}
          >
            1
          </div>


          <div className="flex-1 h-1 bg-gray-300"></div>


          {/* STEP 2 */}

          <div
            className={`
              w-8
              h-8
              rounded-full
              flex
              items-center
              justify-center
              font-bold
              text-white
              ${
                step === 'form' ||
                step === 'report'
                  ? 'bg-pest-600'
                  : 'bg-gray-300'
              }
            `}
          >
            2
          </div>


          <div className="flex-1 h-1 bg-gray-300"></div>


          {/* STEP 3 */}

          <div
            className={`
              w-8
              h-8
              rounded-full
              flex
              items-center
              justify-center
              font-bold
              text-white
              ${
                step === 'report'
                  ? 'bg-pest-600'
                  : 'bg-gray-300'
              }
            `}
          >
            3
          </div>

        </div>


        {/* =================================================
            MAIN CARD
        ================================================= */}

        <div className="bg-white rounded-lg shadow-xl p-8">


          {/* =================================================
              STEP 1
          ================================================= */}

          {step === 'upload' && (

            <div>

              <h2 className="text-2xl font-bold text-gray-800 mb-4">
                Step 1: Upload Insect Image
              </h2>

              <p className="text-gray-600 mb-6">
                Upload a clear image of the insect captured
                in your field trap.
              </p>

              <ImageUpload
                onImageUploaded={handleImageUploaded}
              />

            </div>

          )}


          {/* =================================================
              STEP 2
          ================================================= */}

          {step === 'form' && (

            <div>

              <h2 className="text-2xl font-bold text-gray-800 mb-4">
                Step 2: Additional Information
              </h2>


              {/* Uploaded image information */}

              {uploadedImage?.file && (

                <div className="mb-6 p-4 bg-gray-50 rounded-lg">

                  <p className="text-sm text-gray-600">

                    <span className="font-semibold">
                      Image:
                    </span>{' '}

                    {uploadedImage.file.name}

                  </p>

                </div>

              )}


              {/* Existing detection information */}

              {detectionResult && (

                <div className="mb-4 p-4 bg-pest-50 rounded-lg">

                  <p className="text-pest-900">

                    <span className="font-semibold">
                      Preliminary Detection:
                    </span>{' '}

                    {detectionResult.species ||
                      'Unknown'}

                  </p>


                  {typeof detectionResult.confidence ===
                    'number' && (

                    <p className="text-sm text-pest-800 mt-1">

                      Confidence:{' '}

                      {(
                        detectionResult.confidence * 100
                      ).toFixed(1)}

                      %

                    </p>

                  )}

                </div>

              )}


              {/* Farmer form */}

              <PestForm
                imagePath={
                  uploadedImage?.image_path
                }
                onSubmit={handleFormSubmit}
              />


              {/* Back button */}

              <button
                type="button"
                onClick={handleBack}
                disabled={loading}
                className="mt-4 text-pest-600 hover:text-pest-700 font-semibold disabled:opacity-50"
              >
                ← Back
              </button>


              {/* Loading */}

              {loading && (

                <div className="mt-6 p-4 bg-blue-50 border border-blue-200 rounded-lg">

                  <p className="text-blue-800 font-semibold">
                    🤖 AI is analyzing your insect...
                  </p>

                  <p className="text-blue-700 text-sm mt-1">
                    Identifying species and calculating
                    the field risk.
                  </p>

                </div>

              )}

            </div>

          )}


          {/* =================================================
              STEP 3
          ================================================= */}

          {step === 'report' && (

            <div>

              <h2 className="text-2xl font-bold text-gray-800 mb-4">
                Step 3: Analysis Report
              </h2>


              <Report data={report} />


              <button
                type="button"
                onClick={handleReset}
                className="mt-6 w-full bg-pest-600 hover:bg-pest-700 text-white font-bold py-2 px-4 rounded-md transition"
              >
                Analyze Another Image
              </button>

            </div>

          )}


          {/* =================================================
              ERROR
          ================================================= */}

          {error && (

            <div className="mt-6 p-4 bg-red-50 border border-red-200 rounded-lg">

              <p className="text-red-800 font-semibold">
                ⚠️ Something went wrong
              </p>

              <p className="text-red-700 text-sm mt-1">
                {error}
              </p>

            </div>

          )}

        </div>


        {/* =================================================
            INFORMATION CARDS
        ================================================= */}

        <div className="mt-8 grid grid-cols-1 md:grid-cols-3 gap-4">


          {/* FARMERS */}

          <div className="bg-white p-6 rounded-lg shadow">

            <h3 className="font-semibold text-gray-800 mb-2">
              🌾 For Farmers
            </h3>

            <p className="text-gray-600 text-sm">
              Upload insect photos from your field traps
              and provide the insect count, crop and
              growth stage.
            </p>

          </div>


          {/* AI */}

          <div className="bg-white p-6 rounded-lg shadow">

            <h3 className="font-semibold text-gray-800 mb-2">
              🤖 AI Powered
            </h3>

            <p className="text-gray-600 text-sm">
              YOLOv8 analyzes the insect image and
              identifies the supported pest species.
            </p>

          </div>


          {/* MANAGEMENT */}

          <div className="bg-white p-6 rounded-lg shadow">

            <h3 className="font-semibold text-gray-800 mb-2">
              🛒 Management
            </h3>

            <p className="text-gray-600 text-sm">
              Receive a crop-specific risk assessment
              and relevant management product information.
            </p>

          </div>

        </div>

      </div>

    </div>
  );
};

export default DetectionPage;