import { useEffect, useState } from "react";
import {
  getSalesAnalytics,
  getSalesIntelligence,
  getSalesTrend,
  getProfitTrend,
  getProfitAnalytics,
  getDemandForecast,
  getMLForecast
} from "../api/sales";

function Sales() {
  const [analytics, setAnalytics] = useState({});
  const [intelligence, setIntelligence] = useState({});
  const [salesTrend, setSalesTrend] = useState([]);
  const [profitTrend, setProfitTrend] = useState([]);
  const [profitAnalytics, setProfitAnalytics] = useState({});
  const [forecast, setForecast] = useState({});
  const [mlForecast, setMlForecast] = useState({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [activeTab, setActiveTab] = useState("overview");

  useEffect(() => {
    fetchAllData();
  }, []);

  const fetchAllData = async () => {
    try {
      const [
        analyticsRes,
        intelligenceRes,
        trendRes,
        profitTrendRes,
        profitAnalyticsRes,
        forecastRes,
        mlForecastRes
      ] = await Promise.all([
        getSalesAnalytics(),
        getSalesIntelligence(),
        getSalesTrend(),
        getProfitTrend(),
        getProfitAnalytics(),
        getDemandForecast(),
        getMLForecast()
      ]);

      setAnalytics(analyticsRes);
      setIntelligence(intelligenceRes);
      setSalesTrend(trendRes);
      setProfitTrend(profitTrendRes);
      setProfitAnalytics(profitAnalyticsRes);
      setForecast(forecastRes);
      setMlForecast(mlForecastRes);
    } catch (err) {
      console.error(err);
      setError("Failed to load sales data");
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-black flex items-center justify-center">
        <div className="text-white text-xl">Loading sales data...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen bg-black flex items-center justify-center">
        <div className="text-red-500 text-xl">{error}</div>
      </div>
    );
  }

  return (
    <div className="p-8 bg-black min-h-screen text-white">
      <div className="mb-8">
        <h1 className="text-4xl font-bold mb-2">Sales Analytics</h1>
        <p className="text-gray-400">Comprehensive sales performance and insights</p>
      </div>

      {/* Key Metrics Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
        <div className="bg-gray-900 p-6 rounded-2xl">
          <h3 className="text-gray-400 text-sm mb-2">Total Orders</h3>
          <p className="text-3xl font-bold">{analytics.total_orders || 0}</p>
        </div>
        <div className="bg-gray-900 p-6 rounded-2xl">
          <h3 className="text-gray-400 text-sm mb-2">Total Revenue</h3>
          <p className="text-3xl font-bold text-green-400">${(analytics.total_revenue || 0).toFixed(2)}</p>
        </div>
        <div className="bg-gray-900 p-6 rounded-2xl">
          <h3 className="text-gray-400 text-sm mb-2">Total Profit</h3>
          <p className="text-3xl font-bold text-blue-400">${(profitAnalytics.total_profit || 0).toFixed(2)}</p>
        </div>
        <div className="bg-gray-900 p-6 rounded-2xl">
          <h3 className="text-gray-400 text-sm mb-2">Profit Margin</h3>
          <p className="text-3xl font-bold text-purple-400">{(profitAnalytics.profit_margin || 0).toFixed(1)}%</p>
        </div>
      </div>

      {/* Tabs */}
      <div className="mb-6">
        <div className="flex space-x-4 border-b border-gray-700">
          {["overview", "products", "trends", "forecast"].map((tab) => (
            <button
              key={tab}
              onClick={() => setActiveTab(tab)}
              className={`py-2 px-4 capitalize ${
                activeTab === tab
                  ? "border-b-2 border-blue-500 text-blue-400"
                  : "text-gray-400 hover:text-white"
              }`}
            >
              {tab}
            </button>
          ))}
        </div>
      </div>

      {activeTab === "overview" && (
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Top Selling Products */}
          <div className="bg-gray-900 p-6 rounded-2xl">
            <h3 className="text-xl font-semibold mb-4">Top Selling Products</h3>
            <div className="space-y-3">
              {(intelligence.top_products || []).map((product, idx) => (
                <div key={idx} className="flex justify-between items-center">
                  <span className="text-gray-300">{product.product__name}</span>
                  <span className="font-semibold text-green-400">{product.total_sold} units</span>
                </div>
              ))}
            </div>
          </div>

          {/* Dead Products Alert */}
          <div className="bg-gray-900 p-6 rounded-2xl">
            <h3 className="text-xl font-semibold mb-4 text-red-400">Dead Products Alert</h3>
            <div className="space-y-3">
              {(intelligence.dead_products || []).length === 0 ? (
                <p className="text-gray-400">No dead products detected</p>
              ) : (
                (intelligence.dead_products || []).map((product, idx) => (
                  <div key={idx} className="flex justify-between items-center">
                    <span className="text-gray-300">{product.product__name}</span>
                    <span className="font-semibold text-red-400">{product.total_sold} units</span>
                  </div>
                ))
              )}
            </div>
          </div>
        </div>
      )}

      {activeTab === "products" && (
        <div className="space-y-8">
          {/* Most Profitable Products */}
          <div className="bg-gray-900 p-6 rounded-2xl">
            <h3 className="text-xl font-semibold mb-4">Most Profitable Products</h3>
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b border-gray-700">
                    <th className="text-left text-gray-400 py-3 px-4">Product</th>
                    <th className="text-right text-gray-400 py-3 px-4">Revenue</th>
                    <th className="text-right text-gray-400 py-3 px-4">Cost</th>
                    <th className="text-right text-gray-400 py-3 px-4">Profit</th>
                    <th className="text-right text-gray-400 py-3 px-4">Margin</th>
                    <th className="text-right text-gray-400 py-3 px-4">Units Sold</th>
                  </tr>
                </thead>
                <tbody>
                  {(profitAnalytics.most_profitable || []).map((product, idx) => (
                    <tr key={idx} className="border-b border-gray-800">
                      <td className="text-white py-4 px-4">{product.product}</td>
                      <td className="text-right py-4 px-4 text-green-400">${product.revenue.toFixed(2)}</td>
                      <td className="text-right py-4 px-4 text-red-400">${product.cost.toFixed(2)}</td>
                      <td className="text-right py-4 px-4 text-blue-400">${product.profit.toFixed(2)}</td>
                      <td className="text-right py-4 px-4 text-purple-400">{product.margin}%</td>
                      <td className="text-right py-4 px-4">{product.quantity}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>

          {/* Least Profitable Products */}
          <div className="bg-gray-900 p-6 rounded-2xl">
            <h3 className="text-xl font-semibold mb-4 text-yellow-400">Least Profitable Products</h3>
            <div className="overflow-x-auto">
              <table className="w-full text-sm">
                <thead>
                  <tr className="border-b border-gray-700">
                    <th className="text-left text-gray-400 py-3 px-4">Product</th>
                    <th className="text-right text-gray-400 py-3 px-4">Revenue</th>
                    <th className="text-right text-gray-400 py-3 px-4">Cost</th>
                    <th className="text-right text-gray-400 py-3 px-4">Profit</th>
                    <th className="text-right text-gray-400 py-3 px-4">Margin</th>
                    <th className="text-right text-gray-400 py-3 px-4">Units Sold</th>
                  </tr>
                </thead>
                <tbody>
                  {(profitAnalytics.least_profitable || []).map((product, idx) => (
                    <tr key={idx} className="border-b border-gray-800">
                      <td className="text-white py-4 px-4">{product.product}</td>
                      <td className="text-right py-4 px-4 text-green-400">${product.revenue.toFixed(2)}</td>
                      <td className="text-right py-4 px-4 text-red-400">${product.cost.toFixed(2)}</td>
                      <td className="text-right py-4 px-4 text-blue-400">${product.profit.toFixed(2)}</td>
                      <td className="text-right py-4 px-4 text-purple-400">{product.margin}%</td>
                      <td className="text-right py-4 px-4">{product.quantity}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      )}

      {activeTab === "trends" && (
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Sales Trend */}
          <div className="bg-gray-900 p-6 rounded-2xl">
            <h3 className="text-xl font-semibold mb-4">Sales Trend (Units)</h3>
            <div className="space-y-2 max-h-96 overflow-y-auto">
              {salesTrend.map((item, idx) => (
                <div key={idx} className="flex justify-between items-center">
                  <span className="text-gray-300">{item.date}</span>
                  <span className="font-semibold text-blue-400">{item.revenue} units</span>
                </div>
              ))}
            </div>
          </div>

          {/* Profit Trend */}
          <div className="bg-gray-900 p-6 rounded-2xl">
            <h3 className="text-xl font-semibold mb-4">Profit Trend</h3>
            <div className="space-y-2 max-h-96 overflow-y-auto">
              {profitTrend.map((item, idx) => (
                <div key={idx} className="flex justify-between items-center">
                  <span className="text-gray-300">{item.date}</span>
                  <div className="text-right">
                    <div className="text-green-400">${item.revenue.toFixed(2)}</div>
                    <div className="text-red-400 text-sm">-${item.cost.toFixed(2)}</div>
                    <div className="text-blue-400 font-semibold">${item.profit.toFixed(2)}</div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {activeTab === "forecast" && (
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Demand Forecast */}
          <div className="bg-gray-900 p-6 rounded-2xl">
            <h3 className="text-xl font-semibold mb-4">Demand Forecast</h3>
            <div className="text-center py-8">
              <p className="text-gray-400">{forecast.message || "Forecast data coming soon"}</p>
            </div>
          </div>

          {/* ML Forecast */}
          <div className="bg-gray-900 p-6 rounded-2xl">
            <h3 className="text-xl font-semibold mb-4">ML Forecast</h3>
            <div className="space-y-4">
              <div className="text-sm text-gray-400">
                <p>Model: {mlForecast.model || "Linear Regression"}</p>
                <p>Horizon: {mlForecast.horizon || "Next Week"}</p>
              </div>
              <div className="space-y-2">
                {(mlForecast.predictions || []).map((pred, idx) => (
                  <div key={idx} className="flex justify-between items-center">
                    <span className="text-gray-300">{pred.product || `Product ${idx + 1}`}</span>
                    <span className="font-semibold text-purple-400">{pred.predicted_demand || 0} units</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default Sales;