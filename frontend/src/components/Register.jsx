// src/Register.jsx
import React from 'react';

// Pgae handles user registration, would work on later

const Register = () => {
    /*
    const [formData, setFormData] = useState({
        username: '',
        email: '',
        password: ''
    });

    const { register } = useContext(AuthContext);

    const handleChange = (e) => {
        setFormData({ ...formData, [e.target.name]: e.target.value });
    };

    const handleSubmit = (e) => {
        e.preventDefault();
        register(formData.username, formData.email, formData.password);
    };
    */

    return (
        <>
            <h2>Register Disabled</h2>
            <p>Registration flow is temporarily commented out in frontend.</p>
            {/*
            <form onSubmit={handleSubmit}>
                <input type="text" name="username" placeholder="Username" onChange={handleChange} />
                <input type="email" name="email" placeholder="Email" onChange={handleChange} />
                <input type="password" name="password" placeholder="Password" onChange={handleChange} />
                <button type="submit">Register</button>
            </form>
            */}
        </>
    );
};

export default Register;