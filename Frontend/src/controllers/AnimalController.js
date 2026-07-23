import gatewayApi from '../api/gatewayApi';

export const getAllAnimals = async () => {
    const res = await gatewayApi.get('/catalog/animals');
    return res.data;
};

export const getAnimalById = async (id) => {
    const res = await gatewayApi.get(`/catalog/animals/${id}`);
    return res.data;
};

export const createAnimal = async (data) => {
    const res = await gatewayApi.post('/catalog/animals', data);
    return res.data;
};

export const updateAnimal = async (id, data) => {
    const res = await gatewayApi.put(`/catalog/animals/${id}`, data);
    return res.data;
};

export const deleteAnimal = async (id) => {
    const res = await gatewayApi.delete(`/catalog/animals/${id}`);
    return res.data;
};

export const exportAnimals = async (format) => {
    const res = await gatewayApi.get(`/catalog/animals/export/${format}`, { responseType: 'blob' });
    return res.data;
};
