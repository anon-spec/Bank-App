import { Link, useParams } from "react-router-dom";
import backendClasses from "./backendClasses";

const BackendClassPage = () => {
  const { classId } = useParams();
  const classItem = backendClasses.find((item) => item.id === classId);

  if (!classItem) {
    return (
      <section className="detail-card">
        <h2>Class Not Found</h2>
        <p>The selected backend class page does not exist.</p>
        <Link className="detail-link" to="/">
          Back to class list
        </Link>
      </section>
    );
  }

  return (
    <section className="detail-card" aria-label={`${classItem.className} details`}>
      <p className="module-pill">{classItem.module}</p>
      <h2>{classItem.className}</h2>
      <p>{classItem.purpose}</p>

      <div>
        <h3>Fields</h3>
        <ul>
          {classItem.fields.map((field) => (
            <li key={field}>{field}</li>
          ))}
        </ul>
      </div>

      <div>
        <h3>Methods</h3>
        <ul>
          {classItem.methods.map((method) => (
            <li key={method}>{method}</li>
          ))}
        </ul>
      </div>

      <div>
        <h3>API Template</h3>
        <ul>
          {classItem.apiTemplate.map((route) => (
            <li key={route}>{route}</li>
          ))}
        </ul>
      </div>

      <Link className="detail-link" to="/">
        Back to class list
      </Link>
    </section>
  );
};

export default BackendClassPage;
