import { useEffect, useState } from "react";
import { getProducts, getStockAlerts, getReorderRecommendations } from "../api/inventory";

function Inventory() {
  const [products, setProducts] = useState([]);
  const [alerts, setAlerts] = useState([]);
  const [reorders, setReorders] = useState([]);
  const [filter, setFilter] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [activeTab, setActiveTab] = useState("overview");

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      const [prodRes, alertRes, reorderRes] = await Promise.all([
        getProducts(),
        getStockAlerts(),
        getReorderRecommendations(),
      ]);

      setProducts(prodRes);
      setAlerts(alertRes);
      setReorders(reorderRes);
    } catch (err) {
      console.error(err);
      setError("Failed to load inventory data");
    } finally {
      setLoading(false);
    }
  };

  const statusClass = (stock) => {
    if (stock <= 5) return "text-red-400";
    if (stock <= 20) return "text-yellow-400";
    return "text-green-400";
  };

  const getStatusBadge = (stock) => {
    if (stock <= 5) return { text: "Critical", class: "bg-red-600 text-white" };
    if (stock <= 20) return { text: "Low", class: "bg-yellow-600 text-black" };
    return { text: "OK", class: "bg-green-600 text-white" };
  };

  const mergedData = products.map((p) => {
    const reorder = reorders.find((r) => r.product === p.product_name);
    return {
      ...p,
      reorderQty: reorder ? reorder.recommended_reorder : 0,
      predictedDemand: reorder ? reorder.predicted_demand : 0,
      profitMargin: p.price && p.cost ? ((p.price - p.cost) / p.price * 100).toFixed(1) : 0
    };
  });

  const filtered = mergedData.filter((p) =>
    p.product_name.toLowerCase().includes(filter.toLowerCase())
  );

  const criticalItems = products.filter(p => p.stock <= 5).length;
  const lowStockItems = products.filter(p => p.stock > 5 && p.stock <= 20).length;
  const totalValue = products.reduce((sum, p) => sum + (p.price * p.stock), 0);

  if (loading) {
    return (
      <div className="min-h-screen bg-black flex items-center justify-center">
        <div className="text-white text-xl">Loading inventory...</div>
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
        <h1 className="text-4xl font-bold mb-2">Inventory Management</h1>
        <p className="text-gray-400">Monitor stock levels, alerts, and reorder recommendations</p>
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
        <div className="bg-gray-900 p-6 rounded-2xl">
          <h3 className="text-gray-400 text-sm mb-2">Total Products</h3>
          <p className="text-3xl font-bold">{products.length}</p>
        </div>
        <div className="bg-gray-900 p-6 rounded-2xl">
          <h3 className="text-gray-400 text-sm mb-2">Critical Stock</h3>
          <p className="text-3xl font-bold text-red-400">{criticalItems}</p>
        </div>
        <div className="bg-gray-900 p-6 rounded-2xl">
          <h3 className="text-gray-400 text-sm mb-2">Low Stock</h3>
          <p className="text-3xl font-bold text-yellow-400">{lowStockItems}</p>
        </div>
        <div className="bg-gray-900 p-6 rounded-2xl">
          <h3 className="text-gray-400 text-sm mb-2">Total Value</h3>
          <p className="text-3xl font-bold text-green-400">${totalValue.toFixed(2)}</p>
        </div>
      </div>

      {/* Tabs */}
      <div className="mb-6">
        <div className="flex space-x-4 border-b border-gray-700">
          {["overview", "alerts", "analytics"].map((tab) => (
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

      {/* Search */}
      <div className="mb-6">
        <input
          type="text"
          placeholder="Search products..."
          value={filter}
          onChange={(e) => setFilter(e.target.value)}
          className="px-4 py-2 rounded-lg bg-gray-800 text-white w-full max-w-sm border border-gray-700 focus:border-blue-500 focus:outline-none"
        />
      </div>

      {activeTab === "overview" && (
        <div className="bg-gray-900 rounded-2xl shadow-lg overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr className="border-b border-gray-700">
                <th className="text-left text-gray-400 py-3 px-4">Product</th>
                <th className="text-right text-gray-400 py-3 px-4">Stock</th>
                <th className="text-right text-gray-400 py-3 px-4">Price</th>
                <th className="text-right text-gray-400 py-3 px-4">Cost</th>
                <th className="text-right text-gray-400 py-3 px-4">Margin</th>
                <th className="text-right text-gray-400 py-3 px-4">Reorder Qty</th>
                <th className="text-center text-gray-400 py-3 px-4">Status</th>
              </tr>
            </thead>
            <tbody>
              {filtered.map((p, idx) => {
                const status = getStatusBadge(p.stock);
                return (
                  <tr
                    key={idx}
                    className={`border-b border-gray-800 hover:bg-gray-800/50 ${
                      p.stock <= 5 ? "bg-red-900/10" : ""
                    }`}
                  >
                    <td className="text-white py-4 px-4 font-medium">{p.product_name}</td>
                    <td className={`text-right py-4 px-4 font-semibold ${statusClass(p.stock)}`}>
                      {p.stock}
                    </td>
                    <td className="text-right py-4 px-4 text-green-400">${p.price}</td>
                    <td className="text-right py-4 px-4 text-blue-400">${p.cost || 0}</td>
                    <td className="text-right py-4 px-4 text-purple-400">{p.profitMargin}%</td>
                    <td className="text-right py-4 px-4 text-yellow-400 font-semibold">
                      {p.reorderQty}
                    </td>
                    <td className="text-center py-4 px-4">
                      <span
                        className={`inline-block px-3 py-1 rounded-full text-xs font-semibold ${status.class}`}
                      >
                        {status.text}
                      </span>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}

      {activeTab === "alerts" && (
        <div className="space-y-4">
          {alerts.length === 0 ? (
            <div className="bg-gray-900 p-8 rounded-2xl text-center">
              <p className="text-gray-400">No active alerts</p>
            </div>
          ) : (
            alerts.map((alert, idx) => (
              <div
                key={idx}
                className={`p-6 rounded-2xl ${
                  alert.alert_level === "CRITICAL" ? "bg-red-900/20 border border-red-700" : "bg-yellow-900/20 border border-yellow-700"
                }`}
              >
                <div className="flex items-center justify-between">
                  <div>
                    <h3 className="font-semibold text-lg">{alert.product_name}</h3>
                    <p className="text-gray-300 mt-1">{alert.message}</p>
                    <p className="text-sm text-gray-400 mt-2">Current Stock: {alert.stock}</p>
                  </div>
                  <div className={`px-4 py-2 rounded-full text-sm font-semibold ${
                    alert.alert_level === "CRITICAL" ? "bg-red-600 text-white" : "bg-yellow-600 text-black"
                  }`}>
                    {alert.alert_level}
                  </div>
                </div>
              </div>
            ))
          )}
        </div>
      )}

      {activeTab === "analytics" && (
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Stock Distribution */}
          <div className="bg-gray-900 p-6 rounded-2xl">
            <h3 className="text-xl font-semibold mb-4">Stock Distribution</h3>
            <div className="space-y-3">
              <div className="flex justify-between items-center">
                <span className="text-green-400">In Stock (&gt;20)</span>
                <span className="font-semibold">{products.filter(p => p.stock > 20).length}</span>
              </div>
              <div className="flex justify-between items-center">
                <span className="text-yellow-400">Low Stock (6-20)</span>
                <span className="font-semibold">{lowStockItems}</span>
              </div>
              <div className="flex justify-between items-center">
                <span className="text-red-400">Critical (≤5)</span>
                <span className="font-semibold">{criticalItems}</span>
              </div>
            </div>
          </div>

          {/* Top Reorder Items */}
          <div className="bg-gray-900 p-6 rounded-2xl">
            <h3 className="text-xl font-semibold mb-4">Top Reorder Recommendations</h3>
            <div className="space-y-3">
              {reorders
                .filter(r => r.recommended_reorder > 0)
                .sort((a, b) => b.recommended_reorder - a.recommended_reorder)
                .slice(0, 5)
                .map((r, idx) => (
                  <div key={idx} className="flex justify-between items-center">
                    <span className="text-gray-300">{r.product}</span>
                    <span className="font-semibold text-yellow-400">{r.recommended_reorder}</span>
                  </div>
                ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default Inventory;