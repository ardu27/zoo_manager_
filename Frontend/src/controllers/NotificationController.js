import gatewayApi from '../api/gatewayApi';

export const sendNotification = async (data) => {
    const res = await gatewayApi.post('/notifications/notifications/send', data);
    return res.data;
};

export const getNotifications = async (userId) => {
    const res = await gatewayApi.get(`/notifications/notifications/${userId}`);
    return res.data;
};

export const markNotificationRead = async (notificationId) => {
    const res = await gatewayApi.put(`/notifications/notifications/${notificationId}/read`);
    return res.data;
};
