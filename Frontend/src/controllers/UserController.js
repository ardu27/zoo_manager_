import gatewayApi from '../api/gatewayApi';

export const loginUser = async (data) => {
    const res = await gatewayApi.post('/iam/users/login', data);
    return res.data;
};

export const registerUser = async (data) => {
    const res = await gatewayApi.post('/iam/users/register', data);
    return res.data;
};

export const getAllUsers = async (role = '') => {
    const url = role ? `/iam/users?role=${role}` : '/iam/users';
    const res = await gatewayApi.get(url);
    return res.data;
};

export const exportUsers = async (format) => {
    const res = await gatewayApi.get(`/iam/users/export/${format}`, { responseType: 'blob' });
    return res.data;
};

export const getUserById = async (id) => {
    const res = await gatewayApi.get(`/iam/users/${id}`);
    return res.data;
};

export const updateUser = async (id, data) => {
    const res = await gatewayApi.put(`/iam/users/${id}`, data);
    return res.data;
};

export const deleteUser = async (id) => {
    const res = await gatewayApi.delete(`/iam/users/${id}`);
    return res.data;
};
