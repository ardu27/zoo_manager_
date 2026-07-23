import { useState, useEffect } from 'react';
import { getAllAnimals } from '../controllers/AnimalController';

export const useAnimals = () => {
    const [animals, setAnimals] = useState([]);
    const [loading, setLoading] = useState(true);

    const fetchAnimals = async () => {
        setLoading(true);
        try {
            const data = await getAllAnimals();
            setAnimals(data);
        } catch (err) {
            console.error(err);
        } finally {
            setLoading(false);
        }
    };

    useEffect(() => { fetchAnimals(); }, []);

    return { animals, loading, fetchAnimals };
};
