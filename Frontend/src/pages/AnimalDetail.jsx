import React, { useState, useEffect, useContext } from 'react';
import { useParams, Link } from 'react-router-dom';
import { getAllAnimals } from '../controllers/AnimalController';
import { getSpecimensByAnimalId } from '../controllers/SpecimenController';
import SpecimenCard from '../components/SpecimenCard';
import { LanguageContext } from '../context/LanguageContext';

const AnimalDetail = () => {
    const { id } = useParams();
    const { t } = useContext(LanguageContext);
    const [animal, setAnimal] = useState(null);
    const [specimens, setSpecimens] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const fetchData = async () => {
            try {
                const animalsData = await getAllAnimals();
                const found = animalsData.find(a => a.id === parseInt(id));
                setAnimal(found);

                const specimensData = await getSpecimensByAnimalId(id);
                setSpecimens(specimensData);
            } catch (err) {
                console.error(err);
            } finally {
                setLoading(false);
            }
        };
        fetchData();
    }, [id]);

    if (loading) return <div className="loading">Loading details...</div>;
    if (!animal) return <div>Animal not found.</div>;

    return (
        <div className="animal-detail">
            <Link to="/" className="btn-back">{t('back')}</Link>
            <div className="detail-header">
                <h1>{animal.species}</h1>
                <div className="badges">
                    <span className="badge category">{animal.category}</span>
                    <span className={`badge diet ${animal.dietType.toLowerCase()}`}>{animal.dietType}</span>
                </div>
                <p><strong>{t('habitat')}:</strong> {animal.habitat}</p>
                <p><strong>{t('weight')}:</strong> {animal.avgWeight} kg</p>
                <p><strong>{t('age')}:</strong> {animal.avgAge} yrs</p>
            </div>
            
            <h2>{t('specimens')}</h2>
            <div className="specimen-grid">
                {specimens.map(s => <SpecimenCard key={s.id} specimen={s} />)}
                {specimens.length === 0 && <p>No specimens available.</p>}
            </div>
        </div>
    );
};

export default AnimalDetail;
