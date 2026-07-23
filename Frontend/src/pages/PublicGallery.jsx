import React, { useState, useMemo, useContext } from 'react';
import { LanguageContext } from '../context/LanguageContext';
import { useAnimals } from '../hooks/useAnimals';
import AnimalCard from '../components/AnimalCard';
import FilterBar from '../components/FilterBar';
import SearchBar from '../components/SearchBar';

const PublicGallery = () => {
    const { t } = useContext(LanguageContext);
    const { animals, loading } = useAnimals();
    const [search, setSearch] = useState('');
    const [filters, setFilters] = useState({ category: '', species: '', dietType: '', habitat: '' });

    const handleFilterChange = (key, value) => {
        setFilters(prev => ({ ...prev, [key]: value }));
    };

    const handleClear = () => {
        setFilters({ category: '', species: '', dietType: '', habitat: '' });
        setSearch('');
    };

    const categories = [...new Set(animals.map(a => a.category))];
    const speciesList = [...new Set(animals.map(a => a.species))];
    const dietTypes = [...new Set(animals.map(a => a.dietType))];
    const habitats = [...new Set(animals.map(a => a.habitat))];

    const filterConfig = [
        { key: 'category', label: 'Category', options: categories, value: filters.category },
        { key: 'species', label: 'Species', options: speciesList, value: filters.species },
        { key: 'dietType', label: 'Diet', options: dietTypes, value: filters.dietType },
        { key: 'habitat', label: 'Habitat', options: habitats, value: filters.habitat }
    ];

    const filteredAnimals = useMemo(() => {
        return animals.filter(a => {
            const matchSearch = search === '' || a.species.toLowerCase().includes(search.toLowerCase()) || a.category.toLowerCase().includes(search.toLowerCase());
            const matchCategory = filters.category === '' || a.category === filters.category;
            const matchSpecies = filters.species === '' || a.species === filters.species;
            const matchDiet = filters.dietType === '' || a.dietType === filters.dietType;
            const matchHabitat = filters.habitat === '' || a.habitat === filters.habitat;
            return matchSearch && matchCategory && matchSpecies && matchDiet && matchHabitat;
        }).sort((a, b) => a.species.localeCompare(b.species));
    }, [animals, search, filters]);

    if (loading) return <div className="loading">{t('loading_animals')}</div>;

    return (
        <div className="public-gallery">
            <section className="hero">
                <h1>{t('welcome')}</h1>
                <p>{t('discover_nature')}</p>
            </section>
            
            <div className="controls">
                <SearchBar value={search} onChange={setSearch} />
                <FilterBar filters={filterConfig} onChange={handleFilterChange} onClear={handleClear} />
            </div>

            <div className="animal-grid">
                {filteredAnimals.map(a => <AnimalCard key={a.id} animal={a} />)}
                {filteredAnimals.length === 0 && <p>{t('no_animals')}</p>}
            </div>
        </div>
    );
};

export default PublicGallery;
