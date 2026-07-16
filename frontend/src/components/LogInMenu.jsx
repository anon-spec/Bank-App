import React, { useState } from "react";
// import { useAuth } from "../routes/AuthProvider";
// import { useNavigate, useLocation } from "react-router-dom";

// File handles login menu, would work on later

/*
import { useAuth } from "../routes/AuthProvider";
import { useNavigate, useLocation } from "react-router-dom";
*/

const Login = () => {
    // const [user, setUser] = useState(null);
    const [user] = useState(null);

    /*
    const { login } = useAuth();
    const navigate = useNavigate();
    const location = useLocation();
    const redirectPath = location.state?.path || "";
    const handleLogin = () => {
        login(user);
    };
    */

    return (
        <>
            <h1>Login Disabled</h1>
            <p>Login flow is temporarily commented out in frontend.</p>
            {/*
            <label>Name</label>
            <input type="text" onChange={(e) => setUser(e.target.value)} />
            <button type="submit" onClick={handleLogin}>
                Login
            </button>
            */}
            <p>Selected user placeholder: {String(user)}</p>
        </>
    );
};
export default Login;