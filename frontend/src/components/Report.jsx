import React from 'react';

const RiskIndicator = ({ level }) => {
  const config = {
    GREEN: {
      color: 'bg-green-100 text-green-800',
      text: '🟢 Safe',
      icon: '✓',
    },
    YELLOW: {
      color: 'bg-yellow-100 text-yellow-800',
      text: '🟡 Caution',
      icon: '!',
    },
    RED: {
      color: 'bg-red-100 text-red-800',
      text: '🔴 High Risk',
      icon: '⚠',
    },
  };

  const cfg = config[level] || config.YELLOW;

  return (
    <div
      className={`inline-flex items-center px-3 py-1 rounded-full font-semibold ${cfg.color}`}
    >
      <span className="mr-2">{cfg.icon}</span>
      {cfg.text}
    </div>
  );
};


const Report = ({ data }) => {
  if (!data) return null;

  const isBeneficial = data.is_beneficial === true;

  return (
    <div className="mt-8 bg-white rounded-lg shadow-lg p-6 border-l-4 border-pest-500">

      {/* =====================================================
          HEADER
      ===================================================== */}

      <h2 className="text-2xl font-bold text-gray-800 mb-6">
        Pest Detection Report
      </h2>


      {/* =====================================================
          SPECIES + STATUS
      ===================================================== */}

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">

        {/* Species */}

        <div>
          <h3 className="text-lg font-semibold text-gray-700 mb-2">
            Species Detected
          </h3>

          <p className="text-xl font-bold text-gray-800">
            {data.species || 'Unknown'}
          </p>

          {typeof data.confidence === 'number' && (
            <p className="text-sm text-gray-500 mt-2">
              Confidence:{' '}
              <span className="font-semibold">
                {(data.confidence * 100).toFixed(1)}%
              </span>
            </p>
          )}
        </div>


        {/* Status / Risk */}

        <div>

          {isBeneficial ? (

            <>
              <h3 className="text-lg font-semibold text-gray-700 mb-2">
                Insect Status
              </h3>

              <div className="inline-flex items-center px-3 py-1 rounded-full font-semibold bg-blue-100 text-blue-800">
                <span className="mr-2">💚</span>
                Beneficial Insect
              </div>

              <p className="text-sm text-gray-600 mt-3">
                This insect is beneficial and helps control pests naturally.
              </p>
            </>

          ) : (

            <>
              <h3 className="text-lg font-semibold text-gray-700 mb-2">
                Risk Assessment
              </h3>

              <RiskIndicator level={data.risk_level} />

              {typeof data.count === 'number' && (
                <p className="text-sm text-gray-600 mt-3">
                  Your count:{' '}
                  <span className="font-bold">
                    {data.count}
                  </span>
                </p>
              )}

              {data.count_vs_thresholds && (
                <div className="text-sm text-gray-600 mt-2 space-y-1">

                  {data.count_vs_thresholds.yellow_threshold !== null &&
                    data.count_vs_thresholds.yellow_threshold !== undefined && (
                      <p>
                        🟡 Yellow threshold:{' '}
                        <span className="font-semibold">
                          {data.count_vs_thresholds.yellow_threshold}
                        </span>
                      </p>
                    )}

                  {data.count_vs_thresholds.red_threshold !== null &&
                    data.count_vs_thresholds.red_threshold !== undefined && (
                      <p>
                        🔴 Red threshold:{' '}
                        <span className="font-semibold">
                          {data.count_vs_thresholds.red_threshold}
                        </span>
                      </p>
                    )}

                </div>
              )}
            </>

          )}

        </div>
      </div>


      {/* =====================================================
          PEST INFORMATION
      ===================================================== */}

      {data.pest_info && (
        <div className="mt-6 p-4 bg-gray-50 rounded-lg">

          <h3 className="text-lg font-semibold text-gray-700 mb-2">
            Pest Information
          </h3>

          <p className="text-gray-600">
            {data.pest_info}
          </p>

        </div>
      )}


      {/* =====================================================
          BENEFICIAL NOTE
      ===================================================== */}

      {isBeneficial && (
        <div className="mt-4 p-4 bg-blue-50 border border-blue-200 rounded-lg">

          <h3 className="font-semibold text-blue-900 mb-1">
            💚 Beneficial Insect
          </h3>

          <p className="text-blue-800">
            {data.note ||
              'This insect is beneficial and no pesticide action is required.'}
          </p>

        </div>
      )}


      {/* =====================================================
          RECOMMENDATIONS
      ===================================================== */}

      {data.recommendations && !isBeneficial && (
        <div className="mt-6 p-4 bg-orange-50 rounded-lg border border-orange-200">

          <h3 className="text-lg font-semibold text-orange-900 mb-2">
            Recommendations
          </h3>

          <p className="text-orange-800">
            {data.recommendations}
          </p>

        </div>
      )}


      {/* =====================================================
          PRODUCTS
      ===================================================== */}

      {!isBeneficial &&
        data.products &&
        data.products.length > 0 && (

          <div className="mt-6">

            <h3 className="text-lg font-semibold text-gray-700 mb-4">
              Recommended Products
            </h3>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">

              {data.products.map((product) => (

                <div
                  key={product.id}
                  className="p-4 border border-gray-200 rounded-lg hover:shadow-md transition"
                >

                  <h4 className="font-semibold text-gray-800">
                    {product.name}
                  </h4>

                  {product.type && (
                    <p className="text-sm text-gray-600 mt-1">
                      Type: {product.type}
                    </p>
                  )}

                  {product.description && (
                    <p className="text-sm text-gray-600 mt-2">
                      {product.description}
                    </p>
                  )}

                  {product.url && (
                    <a
                      href={product.url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-block mt-3 text-pest-600 hover:text-pest-700 font-semibold"
                    >
                      View Product →
                    </a>
                  )}

                </div>

              ))}

            </div>
          </div>
        )}


      {/* =====================================================
          BENEFICIAL — NO PRODUCTS
      ===================================================== */}

      {isBeneficial && (
        <div className="mt-6 p-4 bg-green-50 border border-green-200 rounded-lg">

          <p className="text-green-800 font-medium">
            🌱 No pesticide products are recommended because this is a
            beneficial insect.
          </p>

        </div>
      )}

    </div>
  );
};


export default Report;