import axiosInstance from "../services/axiosInstance";

export const getProducts = async () => {
  const response = await axiosInstance.get("/products/");
  return response.data;
};

export const getStockAlerts = async () => {
  const response = await axiosInstance.get("/stock-alerts/");
  return response.data;
};

export const getReorderRecommendations = async () => {
  const response = await axiosInstance.get("/reorder/");
  return response.data;
};