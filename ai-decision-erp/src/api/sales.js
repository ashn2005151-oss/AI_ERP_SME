import axiosInstance from "../services/axiosInstance";

export const getSalesAnalytics = async () => {
  const response = await axiosInstance.get("/sales/analytics/");
  return response.data;
};

export const getSalesIntelligence = async () => {
  const response = await axiosInstance.get("/sales/intelligence/");
  return response.data;
};

export const getSalesTrend = async () => {
  const response = await axiosInstance.get("/sales/trend/");
  return response.data;
};

export const getProfitTrend = async () => {
  const response = await axiosInstance.get("/sales/profit/trend/");
  return response.data;
};

export const getProfitAnalytics = async () => {
  const response = await axiosInstance.get("/sales/profit/analytics/");
  return response.data;
};

export const getDemandForecast = async () => {
  const response = await axiosInstance.get("/sales/forecast/");
  return response.data;
};

export const getMLForecast = async () => {
  const response = await axiosInstance.get("/sales/ml-forecast/");
  return response.data;
};