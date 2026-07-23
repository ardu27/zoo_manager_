import gatewayApi from '../api/gatewayApi';

export const getSpecimensByAnimalId = async (animalId) => {
    const res = await gatewayApi.get(`/catalog/specimens?animal_id=${animalId}`);
    return res.data;
};

export const createSpecimen = async (data) => {
    const res = await gatewayApi.post(`/catalog/specimens`, data);
    return res.data;
};

export const updateSpecimen = async (specimenId, data) => {
    const res = await gatewayApi.put(`/catalog/specimens/${specimenId}`, data);
    return res.data;
};

export const deleteSpecimen = async (specimenId) => {
    const res = await gatewayApi.delete(`/catalog/specimens/${specimenId}`);
    return res.data;
};
