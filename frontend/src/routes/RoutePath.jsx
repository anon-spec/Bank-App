import React from "react";
import { Routes, Route } from "react-router-dom";
import Login from "../components/LogInMenu";
import Register from "../components/Register";
/*import Profile from "../components/viewAccounts";
import Authentication from "../components/viewCustomers";*/
import Authorization from "./Authorization";
import Authentication from "./Authentication";
import PERMISSIONS from "../permissions/Permissions";

const RoutePath = () => {
    return (
        <Routes>
            <Route path="/" element={<Home />} />
            <Route element={<Authorization permissions={[PERMISSIONS.CAN_VIEW_ABOUT]} />}>
                <Route path="about" element={<About />} />
            </Route>
            <Route
                path="profile"
                element={
                    <Authentication>
                        <Profile />
                    </Authentication>
                }
            />
            <Route element={<Authorization permissions={[PERMISSIONS.CAN_VIEW_EXTRA]} />}>
                <Route path="extra" element={<Extra />} />
            </Route>
            <Route path="login" element={<Login />} />
        </Routes>
    );
};
export default RoutePath;