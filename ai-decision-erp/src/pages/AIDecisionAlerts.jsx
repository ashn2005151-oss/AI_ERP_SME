import { useEffect, useState } from "react";
import { getAIDecisionAlerts, sendAlertNotification } from "../api/aiAlerts";

function AIDecisionAlerts() {
  const [alerts, setAlerts] = useState([]);
  const [summary, setSummary] = useState({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [sendingAlert, setSendingAlert] = useState(null);
  const [notificationForm, setNotificationForm] = useState({
    type: 'sms',
    recipient: ''
  });

  useEffect(() => {
    fetchAlerts();
  }, []);

  const fetchAlerts = async () => {
    try {
      const response = await getAIDecisionAlerts();
      setAlerts(response.alerts || []);
      setSummary({
        total: response.total_alerts || 0,
        critical: response.critical_alerts || 0,
        high: response.high_alerts || 0,
        medium: response.medium_alerts || 0,
        low: response.low_alerts || 0
      });
    } catch (err) {
      console.error(err);
      setError("Failed to load AI decision alerts");
    } finally {
      setLoading(false);
    }
  };

  const getPriorityColor = (priority) => {
    switch (priority) {
      case 'CRITICAL': return 'bg-red-600 text-white';
      case 'HIGH': return 'bg-orange-600 text-white';
      case 'MEDIUM': return 'bg-yellow-600 text-black';
      case 'LOW': return 'bg-green-600 text-white';
      default: return 'bg-gray-600 text-white';
    }
  };

  const getTypeIcon = (type) => {
    switch (type) {
      case 'inventory': return '📦';
      case 'sales': return '📈';
      case 'profitability': return '💰';
      case 'business': return '🏢';
      default: return '🤖';
    }
  };

  const handleSendAlert = async (alert) => {
    if (!notificationForm.recipient.trim()) {
      alert("Please enter a recipient");
      return;
    }

    setSendingAlert(alert.product_id || alert.title);

    try {
      await sendAlertNotification(alert, notificationForm.type, notificationForm.recipient);
      alert(`Alert sent via ${notificationForm.type.toUpperCase()}!`);
    } catch (err) {
      console.error(err);
      alert("Failed to send alert. Please try again.");
    } finally {
      setSendingAlert(null);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-black flex items-center justify-center">
        <div className="text-white text-xl">Loading AI Decision Alerts...</div>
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
        <h1 className="text-4xl font-bold mb-2">🤖 AI Decision Alerts</h1>
        <p className="text-gray-400">AI-powered business decisions and automated alerts</p>
      </div>

      {/* Alert Summary Cards */}
      <div className="grid grid-cols-2 md:grid-cols-5 gap-4 mb-8">
        <div className="bg-gray-900 p-4 rounded-2xl text-center">
          <div className="text-2xl font-bold">{summary.total}</div>
          <div className="text-sm text-gray-400">Total Alerts</div>
        </div>
        <div className="bg-red-900 p-4 rounded-2xl text-center">
          <div className="text-2xl font-bold text-red-400">{summary.critical}</div>
          <div className="text-sm text-gray-300">Critical</div>
        </div>
        <div className="bg-orange-900 p-4 rounded-2xl text-center">
          <div className="text-2xl font-bold text-orange-400">{summary.high}</div>
          <div className="text-sm text-gray-300">High</div>
        </div>
        <div className="bg-yellow-900 p-4 rounded-2xl text-center">
          <div className="text-2xl font-bold text-yellow-400">{summary.medium}</div>
          <div className="text-sm text-gray-300">Medium</div>
        </div>
        <div className="bg-green-900 p-4 rounded-2xl text-center">
          <div className="text-2xl font-bold text-green-400">{summary.low}</div>
          <div className="text-sm text-gray-300">Low</div>
        </div>
      </div>

      {/* Notification Settings */}
      <div className="bg-gray-900 p-6 rounded-2xl mb-8">
        <h3 className="text-xl font-semibold mb-4">📱 Alert Notification Settings</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm text-gray-400 mb-2">Notification Type</label>
            <select
              value={notificationForm.type}
              onChange={(e) => setNotificationForm({...notificationForm, type: e.target.value})}
              className="w-full px-3 py-2 bg-gray-800 text-white rounded-lg border border-gray-700 focus:border-blue-500 focus:outline-none"
            >
              <option value="sms">SMS</option>
              <option value="email">Email</option>
              <option value="whatsapp">WhatsApp</option>
            </select>
          </div>
          <div>
            <label className="block text-sm text-gray-400 mb-2">
              Recipient ({notificationForm.type === 'email' ? 'Email' : notificationForm.type === 'sms' ? 'Phone' : 'WhatsApp'})
            </label>
            <input
              type={notificationForm.type === 'email' ? 'email' : 'tel'}
              placeholder={notificationForm.type === 'email' ? 'user@example.com' : '+1234567890'}
              value={notificationForm.recipient}
              onChange={(e) => setNotificationForm({...notificationForm, recipient: e.target.value})}
              className="w-full px-3 py-2 bg-gray-800 text-white rounded-lg border border-gray-700 focus:border-blue-500 focus:outline-none"
            />
          </div>
        </div>
      </div>

      {/* AI Decision Alerts */}
      <div className="space-y-4">
        {alerts.length === 0 ? (
          <div className="bg-gray-900 p-8 rounded-2xl text-center">
            <div className="text-4xl mb-4">✅</div>
            <p className="text-gray-400 text-lg">All systems operating optimally!</p>
            <p className="text-gray-500 text-sm">No critical alerts at this time.</p>
          </div>
        ) : (
          alerts.map((alert, idx) => (
            <div
              key={idx}
              className={`p-6 rounded-2xl border-l-4 ${
                alert.priority === 'CRITICAL' ? 'border-red-500 bg-red-900/20' :
                alert.priority === 'HIGH' ? 'border-orange-500 bg-orange-900/20' :
                alert.priority === 'MEDIUM' ? 'border-yellow-500 bg-yellow-900/20' :
                'border-green-500 bg-green-900/20'
              }`}
            >
              <div className="flex items-start justify-between">
                <div className="flex-1">
                  <div className="flex items-center gap-3 mb-2">
                    <span className="text-2xl">{getTypeIcon(alert.type)}</span>
                    <h3 className="text-xl font-semibold">{alert.title}</h3>
                    <span className={`px-3 py-1 rounded-full text-xs font-semibold ${getPriorityColor(alert.priority)}`}>
                      {alert.priority}
                    </span>
                  </div>

                  <p className="text-gray-300 mb-3">{alert.message}</p>

                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
                    <div>
                      <span className="text-gray-400">Decision:</span>
                      <span className="text-blue-400 ml-2 font-semibold">{alert.decision}</span>
                    </div>
                    {alert.product_name && (
                      <div>
                        <span className="text-gray-400">Product:</span>
                        <span className="text-white ml-2">{alert.product_name}</span>
                      </div>
                    )}
                    {alert.current_stock !== undefined && (
                      <div>
                        <span className="text-gray-400">Current Stock:</span>
                        <span className="text-white ml-2">{alert.current_stock} units</span>
                      </div>
                    )}
                    {alert.profit_margin !== undefined && (
                      <div>
                        <span className="text-gray-400">Profit Margin:</span>
                        <span className="text-white ml-2">{alert.profit_margin}%</span>
                      </div>
                    )}
                  </div>

                  {alert.recommended_action && (
                    <div className="mt-3 p-3 bg-gray-800/50 rounded-lg">
                      <span className="text-gray-400 text-sm">Recommended Action:</span>
                      <p className="text-white text-sm mt-1">{alert.recommended_action}</p>
                    </div>
                  )}
                </div>

                <div className="ml-4">
                  {alert.action_required && (
                    <button
                      onClick={() => handleSendAlert(alert)}
                      disabled={sendingAlert === (alert.product_id || alert.title)}
                      className={`px-4 py-2 rounded-lg font-semibold transition-colors ${
                        sendingAlert === (alert.product_id || alert.title)
                          ? 'bg-gray-600 text-gray-400 cursor-not-allowed'
                          : alert.priority === 'CRITICAL'
                            ? 'bg-red-600 hover:bg-red-700 text-white'
                            : 'bg-blue-600 hover:bg-blue-700 text-white'
                      }`}
                    >
                      {sendingAlert === (alert.product_id || alert.title) ? 'Sending...' : `Send ${notificationForm.type.toUpperCase()} Alert`}
                    </button>
                  )}
                </div>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
}

export default AIDecisionAlerts;