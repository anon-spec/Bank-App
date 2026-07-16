import { Link } from "react-router-dom";
import backendClasses from "./backendClasses";

const BackendClassTemplates = () => {
  return (
    <section className="template-grid" aria-label="backend class templates">
      {backendClasses.map((item) => (
        <article className="template-card" key={`${item.module}-${item.className}`}>
          <header>
            <p className="module-pill">{item.module}</p>
            <h2>{item.className}</h2>
            <p>{item.purpose}</p>
          </header>

          <div>
            <h3>Fields</h3>
            <ul>
              {item.fields.map((field) => (
                <li key={field}>{field}</li>
              ))}
            </ul>
          </div>

          <div>
            <h3>Methods</h3>
            <ul>
              {item.methods.map((method) => (
                <li key={method}>{method}</li>
              ))}
            </ul>
          </div>

          <div>
            <h3>API Template</h3>
            <ul>
              {item.apiTemplate.map((route) => (
                <li key={route}>{route}</li>
              ))}
            </ul>
          </div>

          <Link className="detail-link" to={`/classes/${item.id}`}>
            Open full class page
          </Link>
        </article>
      ))}
    </section>
  );
};

export default BackendClassTemplates;
