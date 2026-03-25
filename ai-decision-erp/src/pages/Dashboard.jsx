import { useEffect, useState } from "react";
import { getDashboardSummary } from "../api/dashboard";
import KPIcard from "../components/KPIcard";
import RevenueTrend from "../components/RevenueTrend";
import ProfitAnalytics from "../components/ProfitAnalytics";

function Dashboard() {
  const [summary, setSummary] = useState(null);
  const [trendData, setTrendData] = useState([]);
  const [profitTrendData, setProfitTrendData] = useState([]);
  const [profitAnalyticsData, setProfitAnalyticsData] = useState(null);

  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const [loadingTrend, setLoadingTrend] = useState(true);
  const [trendError, setTrendError] = useState(null);

  const [loadingProfit, setLoadingProfit] = useState(true);
  const [profitError, setProfitError] = useState(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const dashboardData = await getDashboardSummary();
        setSummary(dashboardData);
      } catch (err) {
        console.error(err);
        setError("Failed to load dashboard summary");
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/sales/trend/")
      .then((res) => res.json())
      .then((data) => {
        setTrendData(data);
        setLoadingTrend(false);
      })
      .catch((err) => {
        console.error(err);
        setTrendError("Failed to load revenue trend");
        setLoadingTrend(false);
      });
  }, []);

  useEffect(() => {
    const fetchProfitData = async () => {
      try {
        const [trendRes, analyticsRes] = await Promise.all([
          fetch("http://127.0.0.1:8000/api/sales/profit/trend/"),
          fetch("http://127.0.0.1:8000/api/sales/profit/analytics/"),
        ]);

        const trendJson = await trendRes.json();
        const analyticsJson = await analyticsRes.json();

        setProfitTrendData(trendJson);
        setProfitAnalyticsData(analyticsJson);
        setLoadingProfit(false);
      } catch (err) {
        console.error(err);
        setProfitError("Failed to load profit analytics");
        setLoadingProfit(false);
      }
    };

    fetchProfitData();
  }, []);

  if (loading) {
    return <div className="text-white text-xl">Loading dashboard...</div>;
  }

  if (error) {
    return <div className="text-red-500 text-xl">{error}</div>;
  }

  if (!summary) {
    return <div className="text-white">No data available</div>;
  }

  return (
    <div className="p-8 bg-black min-h-screen">
      <h1 className="text-white text-3xl font-bold mb-8">
        Dashboard Overview
      </h1>

      {/* KPI Section */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <KPIcard
          title="Total Revenue"
          value={`₹ ${summary.sales.total_revenue}`}
        />

        <KPIcard
          title="Total Orders"
          value={summary.sales.total_orders}
        />

        <KPIcard
          title="Total Products"
          value={summary.inventory.total_products}
        />

        <KPIcard
          title="Low Stock Products"
          value={summary.inventory.low_stock_products}
        />
      </div>

      {/* Revenue Trend Section */}
      {loadingTrend && (
        <div className="text-white mt-10">Loading trend chart...</div>
      )}

      {trendError && (
        <div className="text-red-500 mt-10">{trendError}</div>
      )}

      {!loadingTrend && !trendError && trendData.length > 0 && (
        <RevenueTrend data={trendData} />
      )}

      {/* Profit Analytics Section */}
      {loadingProfit && (
        <div className="text-white mt-10">Loading profit analytics...</div>
      )}

      {profitError && (
        <div className="text-red-500 mt-10">{profitError}</div>
      )}

      {!loadingProfit && !profitError && (
        <ProfitAnalytics
          trendData={profitTrendData}
          analyticsData={profitAnalyticsData}
        />
      )}
    </div>
  );
}

export default Dashboard;

