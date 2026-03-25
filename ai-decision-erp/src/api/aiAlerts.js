import axiosInstance from "../services/axiosInstance";

export const getAIDecisionAlerts = async () => {
  const response = await axiosInstance.get("/ai/decision-alerts/");
  return response.data;
};

export const sendAlertNotification = async (alertData, notificationType, recipient) => {
  // This would be a new endpoint to send notifications
  const response = await axiosInstance.post("/notifications/send/", {
    alert: alertData,
    type: notificationType,
    recipient: recipient
  });
  return response.data;
};