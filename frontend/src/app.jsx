import { BrowserRouter, Link, Route, Routes } from "react-router-dom";
import BackendClassTemplates from "./components/BackendClassTemplates";
import BackendClassPage from "./components/BackendClassPage";
import ViewCustomers from "./components/viewCustomers";
import ViewAccounts from "./components/viewAccounts";
import "./app.css";

const App = () => {
    return (
        <BrowserRouter>
            <div className="template-app">
                <header className="template-header">
                    <div>
                        <h1>Bank App Backend Class Templates</h1>
                        <p>React pages mapped to every backend class and live data views.</p>
                    </div>
                    <nav>
                        <Link to="/">Backend Classes</Link>
                        <Link to="/customers">View Customers</Link>
                        <Link to="/accounts">View Accounts</Link>
                    </nav>
                </header>

                <main>
                    <Routes>
                        <Route path="/" element={<BackendClassTemplates />} />
                        <Route path="/classes/:classId" element={<BackendClassPage />} />
                        <Route path="/customers" element={<ViewCustomers />} />
                        <Route path="/accounts" element={<ViewAccounts />} />
                    </Routes>
                </main>
            </div>
        </BrowserRouter>
    );
};

export default App;