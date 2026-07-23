import gatewayApi from '../api/gatewayApi';

export const getStatsByCategory = async () => {
    const res = await gatewayApi.get('/reporting/report/stats/by-category');
    return res.data;
};

export const getStatsByDiet = async () => {
    const res = await gatewayApi.get('/reporting/report/stats/by-diet');
    return res.data;
};

export const getStatsByHabitat = async () => {
    const res = await gatewayApi.get('/reporting/report/stats/by-habitat');
    return res.data;
};

export const exportWordReport = async () => {
    const res = await gatewayApi.get('/reporting/report/export-word', { responseType: 'blob' });
    return res.data;
};
